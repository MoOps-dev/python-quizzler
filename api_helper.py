import requests
from tkinter import messagebox

def get_request(api, parameters):
    """Makes a GET request and returns the response"""
    try:
        response = requests.get(api, params=parameters)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            messagebox.showwarning(title="Bad Request", message="You are making too many requests, please wait a moment then try again.")
            return ""
    except requests.exceptions.ConnectionError:
        messagebox.showwarning(title="Failed to connect", message="Failed to connect to the targeted API, please check your internet connection or try again later.")
        return ""