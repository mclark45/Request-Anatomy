"""
Exercise: Request Anatomy Lab
Module 4 — REST API Fundamentals
Lesson 5 — Practice Exercise
Estimated time: 35 minutes

Objective: Inspect the full anatomy of HTTP requests and responses.
Understanding this structure is essential for debugging API issues.
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

def print_separator(title):
    """Print a section separator."""
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print('=' * 55)

# ============================================================
# TODO: Implement display_anatomy(response, label)
# It should print:
# --- REQUEST ---
#   Method + URL
#   Request headers (all of them)
#   Request body (if any), pretty-printed as JSON
# --- RESPONSE ---
#   Status code + reason
#   Elapsed time in ms
#   Key headers: Content-Type, Content-Length, ETag, Cache-Control
#   Response body (pretty-printed, truncated if > 500 chars)
# ============================================================
def display_anatomy(response, label):
    """Display the full anatomy of a request/response pair."""
    req = response.request

    print(f"\n--- REQUEST ---")
    # TODO: print method + URL
    print(f"Method: {req.method}")
    print(f"URL: {req.url}")
    # TODO: print all request headers
    print("\nRequest Headers:")
    for header, value in req.headers.items():
        print(f"  {header}: {value}")
    # TODO: print request body (if any)
    print("\nRequest Body:")
    if req.body:
        try:
            body = json.loads(req.body)
            print(json.dumps(body, indent=4))
        except (json.JSONDecodeError, TypeError):
            print(req.body)
    else:
        print("  No request body")

    print(f"\n--- RESPONSE ---")
    # TODO: print status code + reason
    print(f"Status: {response.status_code} {response.reason}")
    # TODO: print elapsed time in ms
    elapsed_ms = response.elapsed.total_seconds() * 1000
    print(f"Elapsed Time: {elapsed_ms:.2f} ms")
    # TODO: print key response headers
    print("\nResponse Headers:")
    key_headers = [
        "Content-Type",
        "Content-Length",
        "ETag",
        "Cache-Control"
    ]

    for header in key_headers:
        print(f"  {header}: {response.headers.get(header, 'Not provided')}")
    # TODO: print response body (pretty-printed)
    print("\nResponse Body:")

    try:
        body = json.dumps(response.json(), indent=4)
    except (json.JSONDecodeError, ValueError):
        body = response.text

    if len(body) > 500:
        print(body[:500] + "\n... (truncated)")
    else:
        print(body)

# ============================================================
# Make 3 requests and display their anatomy
# ============================================================

print_separator("REQUEST 1: GET /users/1")
# TODO: Make the request and call display_anatomy()

response = requests.get(f"{BASE_URL}/users/1")
display_anatomy(response, "GET User")

print_separator("REQUEST 2: POST /posts")
# TODO: POST with json body {"title": "...", "body": "...", "userId": 1}
# TODO: call display_anatomy()
new_post = {
    "title": "My First API Post",
    "body": "Learning how to make HTTP requests with Python.",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=new_post
)

display_anatomy(response, "POST New Post")

print_separator("REQUEST 3: PATCH /posts/1")
# TODO: PATCH with json body {"title": "Updated Title"}
# TODO: call display_anatomy()

updated_post = {
    "title": "Updated Title"
}

response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=updated_post
)

display_anatomy(response, "PATCH Existing Post")
