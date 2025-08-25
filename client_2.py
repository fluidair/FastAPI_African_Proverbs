import requests


url = "http://127.0.0.1:8000/proverbs?proverb_id=0"
response = requests.get(url)

data = response.json()

print(data)