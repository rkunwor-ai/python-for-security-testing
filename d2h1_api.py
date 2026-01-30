import os
import requests

# Basic GET request
# response = requests.get("https://api.github.com")
# print(response.status_code)  # 200
# print(response.json())  # Parse JSON response

# POST request (like API calls)
# Anthropic uses x-api-key header, not Authorization: Bearer
api_key = (os.environ.get("ANTHROPIC_API_KEY") or "").strip().strip('"').strip("'")
if not api_key:
    print("Error: Set ANTHROPIC_API_KEY environment variable with your API key.")
    exit(1)
# Debug: confirm key is loaded (prefix + length only)
print(f"Using API key: {api_key[:16]}... (length {len(api_key)})")

headers = {
    "Content-Type": "application/json",
    "x-api-key": api_key,
    "anthropic-version": "2023-06-01",
}

data = {
    "model": "claude-sonnet-4-20250514",
    "max_tokens": 50,
    "messages": [
        {"role": "user", "content": "Hello"}
    ]
}

response = requests.post(
    "https://api.anthropic.com/v1/messages",
    headers=headers,
    json=data
)

# Check response
if response.status_code == 200:
    result = response.json()
    print(result)
else:
    print(f"Error: {response.status_code}")
    print(response.text)