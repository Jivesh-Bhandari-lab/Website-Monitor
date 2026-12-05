import requests
a=input("Enter the website URL:-")

url=str(a)

try:
    response=requests.get(url,timeout=10)
    if response.status_code==200:
        print(f"Success! {url} is live and readable!")
    else:
        print(f"Alert! {url}returned status code {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Error! Could not fetch any details from {url}\n")
    print(f"The details of error:{e}")