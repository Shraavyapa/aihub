import requests
import os

# You'll need to set these
ENDPOINT = "https://deevelop.services.ai.azure.com/api/projects/proj-default"
API_KEY = input("Enter your AZURE_AIF_API_KEY: ").strip()

headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}

# Test different API versions and paths
test_cases = [
    ("2024-07-01-preview", "/threads"),
    ("2024-05-01-preview", "/threads"),
    ("2024-02-15-preview", "/threads"),
    ("2024-10-01-preview", "/threads"),
    ("2024-07-01-preview", "/agents/threads"),
]

print(f"Testing endpoint: {ENDPOINT}\n")

for api_version, path in test_cases:
    url = f"{ENDPOINT}{path}?api-version={api_version}"
    print(f"Testing: {url}")
    
    try:
        response = requests.post(url, headers=headers, json={})
        print(f"  ✓ SUCCESS! Status: {response.status_code}")
        print(f"  Response: {response.json()}\n")
        break  # Found working combination
    except requests.exceptions.HTTPError as e:
        print(f"  ✗ FAILED: {e.response.status_code} - {e.response.text[:200]}\n")
    except Exception as e:
        print(f"  ✗ ERROR: {str(e)}\n")
