import requests

url = "https://mh5u9w4aw3.re.qweatherapi.com/v7/ocean/tide?location=P2532&date=20251215"
headers = {
    "X-QW-Api-Key": "3316d2b2b35f4beca1ed4b3078189a91"
}

response = requests.get(url, headers=headers)
print(response.text)

print(1)