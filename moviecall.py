import requests
import movie

url = 'http://127.0.0.1:8000/movies'

def get_items():
    response = requests.get(url)
    if response.status_code != 200:
        return 'ERROR'
    else:
        response = response.json()
        return response