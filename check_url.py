import requests
url = input("Enter the URL to check: ")
response = requests.get(url)
print(response.status_code)
