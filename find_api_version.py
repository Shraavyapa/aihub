import requests

ENDPOINT = "https://deevelop.services.ai.azure.com/api/projects/proj-default"
TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiIsIng1dCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyIsImtpZCI6InJ0c0ZULWItN0x1WTdEVlllU05LY0lKN1ZuYyJ9.eyJhdWQiOiJodHRwczovL2FpLmF6dXJlLmNvbS8iLCJpc3MiOiJodHRwczovL3N0cy53aW5kb3dzLm5ldC85OWQ2MjRiOS01NWYzLTQ5ODQtYmI5YS0yOGQ1ODM4NTE2MmQvIiwiaWF0IjoxNzY1MTk3MDQwLCJuYmYiOjE3NjUxOTcwNDAsImV4cCI6MTc2NTIwMjQyOCwiYWNyIjoiMSIsImFpbyI6IkFiUUFTLzhhQUFBQVdpUVEyMkd1UFd3bVdXUVY2U0ZaMzdkVENOTG5zM1ZKdlp0YmNPbVQwanhTc0t1aDVVMHY1bDlZakhIemxHTGhPdEpZUFlHMk4wTkZIUWszR2puQTZzZExqWjJXWnhMaW4wWUtFaXhFNmo3SURHbG1BOWlqcVYxMzZVTUNvTmZxaFgyN1FrcExGU24rRzJGTm4wOXo2RWpHVzY3TFJiMlNOem93OWpIdnh1S1ZucHdwWFM2RUprM1B3a1lCc0FBL2ZmL200aW1KTVR0RkFBbUxwd1lpMVozV1o1MytrZ3hVWG1WQS9pNGxHazA9IiwiYWx0c2VjaWQiOiI1OjoxMDAzMjAwMkQ0RjFFRUI2IiwiYW1yIjpbInB3ZCIsIm1mYSJdLCJhcHBpZCI6IjA0YjA3Nzk1LThkZGItNDYxYS1iYmVlLTAyZjllMWJmN2I0NiIsImFwcGlkYWNyIjoiMCIsImVtYWlsIjoiU2hyYWF2eWEuUEFAa3luZHJ5bC5jb20iLCJmYW1pbHlfbmFtZSI6IlAgQSIsImdpdmVuX25hbWUiOiJTaHJhYXZ5YSIsImlkcCI6Imh0dHBzOi8vc3RzLndpbmRvd3MubmV0L2YyNjBkZjM2LWJjNDMtNDI0Yy04ZjQ0LWM4NTIyNjY1N2IwMS8iLCJpZHR5cCI6InVzZXIiLCJpcGFkZHIiOiIxMzAuNDEuMTgxLjY1IiwibmFtZSI6IlAgQSBTaHJhYXZ5YSIsIm9pZCI6IjgwYzg5MWVkLTRkMzYtNGI0MS1iMmQ0LWJjM2NhOTQyMzhkMCIsInB1aWQiOiIxMDAzMjAwNEFDRkNEOEU4IiwicmgiOiIxLkFWQUF1U1RXbWZOVmhFbTdtaWpWZzRVV0xWOXZwaGpmMnhkTW5kY1dOSEVxbkw3LUFIaFFBQS4iLCJzY3AiOiJ1c2VyX2ltcGVyc29uYXRpb24iLCJzaWQiOiIwMGE5ZGM3OS1mMzlkLTUxZjItMTc3Zi0xZjljNjExNjgwZWYiLCJzdWIiOiJxT1htQ2VyUkRmcUhzcGJfcWFaN3BHa0FpWlNOQnVUM3hLZm1IVjJDM2VzIiwidGlkIjoiOTlkNjI0YjktNTVmMy00OTg0LWJiOWEtMjhkNTgzODUxNjJkIiwidW5pcXVlX25hbWUiOiJTaHJhYXZ5YS5QQUBreW5kcnlsLmNvbSIsInV0aSI6Ii1RT3B4U3lfLVVpUFliZk9xSWM4QUEiLCJ2ZXIiOiIxLjAiLCJ4bXNfYWN0X2ZjdCI6IjMgNSIsInhtc19mdGQiOiJaN0R2NkZVTXpqdVJ5VXZRdGFXLUFldlBLUUpHcEVvYnBHNXdIYm5uTWhBQmRYTjNaWE4wTXkxa2MyMXoiLCJ4bXNfaWRyZWwiOiI1IDI0IiwieG1zX3N1Yl9mY3QiOiIzIDQifQ.r9PyDPLk9pOb8JUwZe2jVLWiGxg9WsstZKQOBCwer91usYaC8Dl52sK8fUz2nw4Kt3VQLd3lVhaW5Iaeq1WqxFRM6vw5bXxo3TXoTP65Tyr5OlsnZz7ERJRTO_Eh3mdmLpwhAXUnEQaBqzFWsk_nosoLpv1tJLTDE4--4XXvqTvfORtFK352kf7kYWxVr6vLCjCYXnVlrSUuZTZVUhk3M7ifooFirzWsVkCuEHRt4VYluLGS_3OFh-3cKd89LCeYb1x6LLM0ht0egEMKBaKikSKfM_pMKb_6UDa2oRnQoVgUTOW8pqOqn8gwFwf8uw43V_wXqR0Det4BdqFXJmA8NQ"

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}"
}

# Try different API versions
versions = [
    "2024-12-01-preview",
    "2024-10-01-preview",
    "2024-08-01-preview",
    "2024-07-01-preview",
    "2024-05-01-preview",
    "2024-02-15-preview",
    "2023-12-01-preview",
]

print("Testing different API versions...")
print("=" * 70)

for version in versions:
    url = f"{ENDPOINT}/threads?api-version={version}"
    print(f"\nTrying: api-version={version}")
    
    try:
        response = requests.post(url, headers=headers, json={})
        response.raise_for_status()
        thread_data = response.json()
        print(f"   ✓✓✓ SUCCESS! This version works!")
        print(f"   Thread created: {thread_data.get('id')}")
        print(f"\n{'=' * 70}")
        print(f"USE THIS API VERSION: {version}")
        print(f"{'=' * 70}")
        break
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 400 and "not supported" in e.response.text:
            print(f"   ✗ Not supported")
        elif e.response.status_code == 401:
            print(f"   ✗ Permission denied (but version might be valid)")
        else:
            print(f"   ✗ {e.response.status_code}: {e.response.text[:100]}")
    except Exception as e:
        print(f"   ✗ Error: {str(e)}")
