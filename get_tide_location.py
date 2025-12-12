import requests

url = "https://mh5u9w4aw3.re.qweatherapi.com/geo/v2/poi/lookup?type=TSTA&location=119.53,26.66&number=20"
headers = {
    "X-QW-Api-Key": "3316d2b2b35f4beca1ed4b3078189a91"
}

response = requests.get(url, headers=headers)
print(response.text)


