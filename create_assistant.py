import requests
import subprocess
import json

# Get token
token = subprocess.run(
    ["az", "account", "get-access-token", "--resource", "https://ai.azure.com/", "--query", "accessToken", "-o", "tsv"],
    capture_output=True, text=True, check=True
).stdout.strip()

ENDPOINT = "https://deevelop.services.ai.azure.com/openai"
API_VERSION = "2024-05-01-preview"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {token}"
}

# Create an assistant for Dockerfile generation
assistant_payload = {
    "model": "gpt-4",  # or whatever model you have deployed
    "name": "Dockerfile Generator",
    "instructions": "You are a DevOps expert. Generate production-ready Dockerfiles for applications based on the code and requirements provided. Always provide clean, working Dockerfile content without markdown code fences.",
    "tools": []
}

url = f"{ENDPOINT}/assistants?api-version={API_VERSION}"
print(f"Creating assistant at: {url}\n")

try:
    response = requests.post(url, headers=headers, json=assistant_payload)
    response.raise_for_status()
    assistant_data = response.json()
    assistant_id = assistant_data['id']
    
    print("✓ SUCCESS! Assistant created!")
    print(f"\nAssistant ID: {assistant_id}")
    print(f"Name: {assistant_data.get('name')}")
    print(f"Model: {assistant_data.get('model')}")
    print("\n" + "=" * 70)
    print("UPDATE YOUR GITHUB SECRET:")
    print(f"AZURE_AIF_AGENT_ID = {assistant_id}")
    print("=" * 70)
    
except requests.exceptions.HTTPError as e:
    print(f"✗ FAILED: {e.response.status_code}")
    print(f"Response: {e.response.text}")
    
    if "model" in e.response.text.lower() or "deployment" in e.response.text.lower():
        print("\n❌ Model not found!")
        print("You need to deploy a model first in Azure OpenAI.")
        print("Check which models you have deployed and update the 'model' field.")
except Exception as e:
    print(f"✗ ERROR: {str(e)}")
