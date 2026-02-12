import requests

URL = "http://127.0.0.1:5000/data"

response = requests.get(URL).json()

print("GET functionality -->")
print(response)

new_data = {"Country": "ITALY", "lat": 41.87, "lon": 12.56 }
response_post = requests.post(URL, json=new_data)
print("POST functionality -->")
print(response_post.json())



