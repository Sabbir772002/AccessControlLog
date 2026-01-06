"""
Manual API Test Script
This script demonstrates how to test the Access Control Log API endpoints
"""

import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/logs/"

print("=" * 60)
print("Access Control Log API - Manual Test Script")
print("=" * 60)

# Test 1: Create a new access log (POST)
print("\n1. Creating a new access log (POST /api/logs/)...")
new_log = {
    "card_id": "C1001",
    "door_name": "Main Entrance",
    "access_granted": True
}
try:
    response = requests.post(BASE_URL, json=new_log)
    if response.status_code == 201:
        print("✓ Success! Access log created:")
        print(json.dumps(response.json(), indent=2))
        log_id = response.json()['id']
    else:
        print(f"✗ Failed with status code: {response.status_code}")
        log_id = None
except Exception as e:
    print(f"✗ Error: {e}")
    log_id = None

# Test 2: Create another log with denied access
print("\n2. Creating another access log with denied access...")
denied_log = {
    "card_id": "C1002",
    "door_name": "Back Door",
    "access_granted": False
}
try:
    response = requests.post(BASE_URL, json=denied_log)
    if response.status_code == 201:
        print("✓ Success! Denied access log created")
    else:
        print(f"✗ Failed with status code: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 3: List all access logs (GET)
print("\n3. Listing all access logs (GET /api/logs/)...")
try:
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        logs = response.json()
        print(f"✓ Success! Found {len(logs)} access log(s):")
        for log in logs[:3]:  # Show first 3 logs
            print(f"  - ID {log['id']}: {log['card_id']} at {log['door_name']} - {'GRANTED' if log['access_granted'] else 'DENIED'}")
    else:
        print(f"✗ Failed with status code: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 4: Filter by card_id
print("\n4. Filtering by card_id (GET /api/logs/?card_id=C1001)...")
try:
    response = requests.get(f"{BASE_URL}?card_id=C1001")
    if response.status_code == 200:
        logs = response.json()
        print(f"✓ Success! Found {len(logs)} log(s) for card C1001")
    else:
        print(f"✗ Failed with status code: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 5: Retrieve a single log
if log_id:
    print(f"\n5. Retrieving single log (GET /api/logs/{log_id}/)...")
    try:
        response = requests.get(f"{BASE_URL}{log_id}/")
        if response.status_code == 200:
            print("✓ Success! Retrieved log:")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"✗ Failed with status code: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 6: Update the log
    print(f"\n6. Updating log (PUT /api/logs/{log_id}/)...")
    updated_log = {
        "card_id": "C1003",
        "door_name": "Side Entrance",
        "access_granted": False
    }
    try:
        response = requests.put(f"{BASE_URL}{log_id}/", json=updated_log)
        if response.status_code == 200:
            print("✓ Success! Log updated:")
            print(json.dumps(response.json(), indent=2))
        else:
            print(f"✗ Failed with status code: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 7: Delete the log
    print(f"\n7. Deleting log (DELETE /api/logs/{log_id}/)...")
    try:
        response = requests.delete(f"{BASE_URL}{log_id}/")
        if response.status_code == 204:
            print("✓ Success! Log deleted (204 No Content)")
        else:
            print(f"✗ Failed with status code: {response.status_code}")
    except Exception as e:
        print(f"✗ Error: {e}")

print("\n" + "=" * 60)
print("Test completed! Check system_events.log for signal logs.")
print("=" * 60)
