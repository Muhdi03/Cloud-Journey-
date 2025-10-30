import requests
import time

print("Waiting for server to start...")
time.sleep(2)  # Give the server time to start

try:
    response = requests.get('http://127.0.0.1:5000/')
    print(f"Status code: {response.status_code}")
    print("Response content:")
    print(response.text)
except Exception as e:
    print(f"Error connecting to server: {e}")