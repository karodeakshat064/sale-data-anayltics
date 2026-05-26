import requests

api_url = "https://bfhldevapigw.healthrx.co.in/memgraph-visualization/get-dataset"
try:
    response = requests.get(api_url)
    print("Status:", response.status_code)
    print("JSON:", response.json())
except Exception as e:
    print("Error:", e)
