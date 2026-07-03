# Ordered imports, stdlib first, then third-party
import hashlib
import hmac
import json
from pprint import pprint

import requests

# environment variables in UPPER_SNAKE_CASE
SECRET = "hg2026_python_engineer@!"

# better variable name, and the endpoint is /apply, the whole thing is a URL
APPLICATION_URL = "https://howgood-apply-api.howgood.workers.dev/apply"

def make_signature(serialized_payload: str) -> str:
    # computes the hashed signature of a given string
    hash_message = hmac.new(SECRET.encode(), serialized_payload.encode(), hashlib.sha256)
    return hash_message.hexdigest()

def make_request() -> bool:
    # makes a POST request and returns boolean success
    payload = {
        "name": "Patrick Childers",
        "email": "PatrickChildersIT@gmail.com",
        "resume": "https://github.com/PatrickChildersIT/patrickchildersit.github.io/blob/7771a7c09e416a07b9dbb2adece51c623a362daa/Childers%2C%20Patrick%20Resume.pdf",       # URL to your resume
        "location": "Greenfield, Indiana",     # e.g. "New York, NY"
        "linkedin": "https://www.linkedin.com/in/patrickchildersit/",
        "codeLink": "https://github.com/PatrickChildersIT/howgood-application",     # URL to the repo/gist containing THIS script
        "yearsPython": 4,
        "yearsDjango": 0,
    }
    data = json.dumps(payload)
    signature = make_signature(data)
    headers = {
        "Content-Type": "application/json",
        "X-HMAC-Signature": signature,
    }
    result = requests.post(APPLICATION_URL, data=data, headers=headers)
    if result.status_code != 201:
        pprint(result.status_code, result.json())
    return result.status_code == 201

def main():
    success = make_request()
    if success:
        pprint("submitted successfully")
    else:
        pprint("try again")

if __name__ == "__main__":
    main()