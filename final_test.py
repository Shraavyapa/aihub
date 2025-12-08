import requests
import json

ENDPOINT = "https://deevelop.services.ai.azure.com/api/projects/proj-default"
AGENT_ID = "asst_Vp8E7rNjRPuduUTwW7fOWxcd"

# Paste the fresh token here
TOKEN = input("Paste fresh token from clipboard (Ctrl+V): ").strip()

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

# Try versions likely to work
versions_to_try = [
    ("1.0", "/agents/threads"),
    ("v1.0", "/agents/threads"),
    ("2024-05-01-preview", "/agents/threads"),
]

print("\n" + "=" * 70)
print("FINDING CORRECT API VERSION")
print("=" * 70)

working_config = None

for version, path in versions_to_try:
    url = f"{ENDPOINT}{path}?api-version={version}"
    print(f"\nTrying: {path}?api-version={version}")
    
    try:
        response = requests.post(url, headers=headers, json={})
        response.raise_for_status()
        thread_data = response.json()
        thread_id = thread_data.get('id')
        print(f"   ✓✓✓ SUCCESS! Thread ID: {thread_id}")
        
        working_config = {
            "path": path,
            "version": version,
            "thread_id": thread_id
        }
        break
    except requests.exceptions.HTTPError as e:
        print(f"   ✗ {e.response.status_code}: {e.response.text[:150]}")
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")

if working_config:
    print("\n" + "=" * 70)
    print("✓✓✓ FOUND WORKING CONFIGURATION! ✓✓✓")
    print("=" * 70)
    print(f"Base Path: {working_config['path']}")
    print(f"API Version: {working_config['version']}")
    print(f"\nUpdate doc.py with:")
    print(f"  API_VERSION = \"{working_config['version']}\"")
    print(f"  Use path: {{AIF_ENDPOINT}}{working_config['path']}?api-version={{API_VERSION}}")
    print("=" * 70)
else:
    print("\n❌ NO WORKING CONFIGURATION FOUND")
    print("Please check the Azure AI Foundry documentation for the correct API version")
