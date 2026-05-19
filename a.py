import os
import hmac
import hashlib
from fastapi import FastAPI, Request, HTTPException, Header
from dotenv import load_dotenv
import os
load_dotenv()

# In a real app, load these securely from your environment variables
GITHUB_WEBHOOK_SECRET = os.getenv("GITHUB_WEBHOOK_SECRET", "your_webhook_secret_here")
GITHUB_ACCESS_TOKEN = os.getenv("GITHUB_ACCESS_TOKEN", "your_github_pat_here")

app = FastAPI()

def verify_signature(payload_body: bytes, signature_header: str) -> bool:
    """Verifies that the webhook payload came from GitHub using HMAC-SHA256."""
    if not signature_header:
        return False
    
    # GitHub signatures are prefixed with 'sha256='
    sha_name, signature = signature_header.split('=')
    if sha_name != 'sha256':
        return False

    # Compute local signature
    mac = hmac.new(
        GITHUB_WEBHOOK_SECRET.encode('utf-8'), 
        msg=payload_body, 
        digestmod=hashlib.sha256
    )
    return hmac.compare_digest(mac.hexdigest(), signature)


def generate_karma_box() -> str:
    """Generates the requested asterisk box format."""
    return (
        "*********\n"
        "* karma *\n"
        "*********"
    )


def post_github_comment(comments_url: str, body_text: str):
    """Sends a POST request back to GitHub to drop the comment."""
    import requests
    
    headers = {
        "Authorization": f"Bearer {GITHUB_ACCESS_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }
    payload = {"body": body_text}
    
    response = requests.post(comments_url, json=payload, headers=headers)
    return response.status_code


@app.post("/webhook")
async def github_webhook(request: Request, x_hub_signature_256: str = Header(None)):
    # 1. Capture the raw bytes of the incoming request body
    body_bytes = await request.body()
    
    # 2. Verify Security Secret
    if not verify_signature(body_bytes, x_hub_signature_256):
        raise HTTPException(status_code=401, detail="Invalid webhook signature")

    # 3. Parse JSON payload
    payload = await request.json()
    
    # Check if this is a PR open/edit action or an issue/PR comment action
    pr_body = ""
    comments_url = ""
    
    if "pull_request" in payload:
        # Triggered by PR description
        pr_body = payload["pull_request"].get("body", "")
        # GitHub treats PR comments as Issue comments under the hood for API paths
        comments_url = payload["pull_request"].get("comments_url", "")
    elif "comment" in payload:
        # Triggered by a comment inside the PR
        pr_body = payload["comment"].get("body", "")
        # Get the comments URL from the issue object
        comments_url = payload["issue"].get("comments_url", "")

    # 4. Look for the trigger command
    if pr_body and "@karma" in pr_body:
        karma_box = generate_karma_box()
        
        # 5. Execute action back to GitHub
        status = post_github_comment(comments_url, karma_box)
        if status == 201:
            return {"status": "success", "message": "Karma comment posted."}
        else:
            return {"status": "error", "message": f"GitHub API responded with code {status}"}

    return {"status": "ignored", "message": "No @karma command detected."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=1032)