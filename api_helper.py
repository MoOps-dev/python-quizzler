import requests

def get_request(api, parameters):
    response = requests.get(api, params=parameters)
    response.raise_for_status()
    return response.json()