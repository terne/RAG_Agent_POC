import requests

url = "http://127.0.0.1:8000/chat"
data = {"question": "Who is Anders Holm?"}

response = requests.post(url, json=data)
print(response.json())
