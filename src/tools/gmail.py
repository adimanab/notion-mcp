from mcp.client import MCPClient
from config import get_gmail_oauth_key

gmail_client = MCPClient(
    base_url="https://gmailmcp.googleapis.com/mcp/v1",
    token=get_gmail_oauth_key()
)

def send_email(to: str, subject: str, body: str):
    return gmail_client.call("send_email", {
        "to": to,
        "subject": subject,
        "body": body
    })


SEND_EMAIL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "send_email",
        "description": "Send an email via Gmail",
        "parameters": {
            "type": "object",
            "properties": {
                "to": {"type": "string"},
                "subject": {"type": "string"},
                "body": {"type": "string"}
            },
            "required": ["to", "subject", "body"]
        }
    }
}