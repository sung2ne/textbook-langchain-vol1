import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
data = response.json()  # JSON → Python dict
