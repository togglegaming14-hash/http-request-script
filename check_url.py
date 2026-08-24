import requests
url = requests.get('https://httpbin.org/get')
print(url.status_code)
