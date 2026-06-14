import requests
import time

# URL of the NodeMCU
base_url = "http://192.168.4.1/"

try:
    # Send the first request to set the state to 'J'
    response_j = requests.get(f"{base_url}?State=F")
    print(f"Response for State=J: {response_j.status_code}, {response_j.text}")

    # Wait for 5 seconds
    time.sleep(1)

    # Send the second request to set the state to 'I'
    response_i = requests.get(f"{base_url}?State=S")
    print(f"Response for State=I: {response_i.status_code}, {response_i.text}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred: {e}")
