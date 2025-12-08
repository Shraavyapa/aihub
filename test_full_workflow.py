import requests
import json

ENDPOINT = "https://deevelop.services.ai.azure.com/api/projects/proj-default"
API_VERSION = "2024-07-01-preview"
API_KEY = input("Enter your AZURE_AIF_API_KEY: ").strip()
AGENT_ID = "asst_Vp8E7rNjRPuduUTwW7fOWxcd"

headers = {
    "Content-Type": "application/json",
    "api-key": API_KEY
}

print("=" * 60)
print("FULL WORKFLOW TEST")
print("=" * 60)

try:
    # Step 1: Create thread
    url = f"{ENDPOINT}/threads?api-version={API_VERSION}"
    print(f"\n1. Creating thread...")
    print(f"   POST {url}")
    
    response = requests.post(url, headers=headers, json={})
    response.raise_for_status()
    thread_data = response.json()
    thread_id = thread_data['id']
    print(f"   ✓ Thread created: {thread_id}")
    
    # Step 2: Post message
    url = f"{ENDPOINT}/threads/{thread_id}/messages?api-version={API_VERSION}"
    print(f"\n2. Posting message...")
    print(f"   POST {url}")
    
    message_payload = {
        "role": "user",
        "content": "Say hello"
    }
    response = requests.post(url, headers=headers, json=message_payload)
    response.raise_for_status()
    message_data = response.json()
    print(f"   ✓ Message posted: {message_data.get('id')}")
    
    # Step 3: Create run
    url = f"{ENDPOINT}/threads/{thread_id}/runs?api-version={API_VERSION}"
    print(f"\n3. Creating run with agent...")
    print(f"   POST {url}")
    
    run_payload = {
        "assistant_id": AGENT_ID,
        "instructions": "Respond briefly"
    }
    response = requests.post(url, headers=headers, json=run_payload)
    response.raise_for_status()
    run_data = response.json()
    run_id = run_data['id']
    status = run_data.get('status')
    print(f"   ✓ Run created: {run_id}")
    print(f"   Status: {status}")
    
    # Step 4: Check run status
    url = f"{ENDPOINT}/threads/{thread_id}/runs/{run_id}?api-version={API_VERSION}"
    print(f"\n4. Checking run status...")
    print(f"   GET {url}")
    
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    run_status = response.json()
    print(f"   ✓ Status: {run_status.get('status')}")
    
    print("\n" + "=" * 60)
    print("✓ ALL TESTS PASSED!")
    print("=" * 60)
    print("\nThe API endpoints and authentication are working correctly.")
    print("Your doc.py should work in the GitHub Actions workflow.")
    
except requests.exceptions.HTTPError as e:
    print(f"\n✗ FAILED: {e.response.status_code}")
    print(f"Response: {e.response.text}")
    print("\nError details:")
    try:
        error_data = e.response.json()
        print(json.dumps(error_data, indent=2))
    except:
        pass
except Exception as e:
    print(f"\n✗ ERROR: {str(e)}")
