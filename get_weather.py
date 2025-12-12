import requests
import gzip
from io import BytesIO

url = "https://mh5u9w4aw3.re.qweatherapi.com/v7/weather/now?location=101010100"
headers = {
    "X-QW-Api-Key": "3316d2b2b35f4beca1ed4b3078189a91",
    "Accept-Encoding": "gzip"
}

response = requests.get(url, headers=headers)

print(response.text)




