import json
from src.llm import generate_response


async def app(session):
    while True:
        try:
            user_input = input("You > ").strip()

            if not user_input:
                continue

            if user_input.lower() in {"--help", "-h"}:
                print("exit or \\q: quit the agent")
                print("\\tools: list available tools")
                print("")
                continue

            if user_input.lower() == "\\tools":
                print("Available tools: ")
                cnt = 1
                for tools in session.tools:
                    print(f"{cnt}. {tools["function"]["name"].capitalize()}: {tools["function"]["description"].strip().capitalize()}")
                    cnt += 1
                print("")
                continue

            if user_input.lower() in {"exit", "\\q"}:
                print("Goodbye!")
                break

            # Add user message
            session.messages.append({"role": "user", "content": user_input})

            while True:
                # Get agent response (includes tool calls if needed)
                response = generate_response(messages=session.messages, tools=session.tools)

                if response["tool_calls"]:
                    for call in response["tool_calls"]:
                        print(f"Calling tool: {call.function.name}")
                        result = await session.call_tool(
                            call.function.name,
                            args = json.loads(call.function.arguments)
                        )

                        session.messages.append({
                            "role": "tool",
                            "tool_name": call.function.name,
                            "content": str(result)
                        })
                else:
                    print("Agent > ", response["content"])
                    session.messages.append({
                        "role": "assistant",
                        "content": response["content"]
                    })
                    break

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")
