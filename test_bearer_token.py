import requests
import subprocess
import json

# Get Entra token using Azure CLI
print("Getting Entra token from Azure CLI...")
try:
    result = subprocess.run(
        ["az", "account", "get-access-token", "--resource", "https://ai.azure.com/", "--query", "accessToken", "-o", "tsv"],
        capture_output=True,
        text=True,
        check=True
    )
    token = result.stdout.strip()
    print(f"✓ Got token (length: {len(token)})\n")
except subprocess.CalledProcessError as e:
    print(f"✗ Failed to get token: {e}")
    print("Make sure you're logged in with: az login")
    exit(1)

# Test API with Bearer token
ENDPOINT = "https://deevelop.services.ai.azure.com/api/projects/proj-default"
API_VERSION = "2024-07-01-preview"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}

url = f"{ENDPOINT}/threads?api-version={API_VERSION}"
print(f"Testing: {url}")
print(f"Auth: Bearer token\n")

try:
    response = requests.post(url, headers=headers, json={})
    response.raise_for_status()
    print(f"✓ SUCCESS! Status: {response.status_code}")
    thread_data = response.json()
    print(f"Response: {json.dumps(thread_data, indent=2)}")
    print(f"\n✓ Thread created with ID: {thread_data.get('id')}")
except requests.exceptions.HTTPError as e:
    print(f"✗ FAILED: {e.response.status_code}")
    print(f"Response: {e.response.text}")
except Exception as e:
    print(f"✗ ERROR: {str(e)}")
