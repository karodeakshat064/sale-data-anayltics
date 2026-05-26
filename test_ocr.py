import requests
import json

url = "https://api.ocr.space/parse/image"

payload = {
    'apikey': 'helloworld',
    'language': 'eng',
    'isOverlayRequired': False
}

with open("page_1.png", 'rb') as f:
    files = {
        'file': f
    }
    response = requests.post(url, data=payload, files=files)
    print("Status:", response.status_code)
    try:
        res_json = response.json()
        print("Response keys:", res_json.keys())
        if 'ParsedResults' in res_json:
            for result in res_json['ParsedResults']:
                print("Parsed Text Preview:")
                print(result.get('ParsedText', '')[:1000])
        else:
            print("Response:", res_json)
    except Exception as e:
        print("Error parsing JSON:", e)
        print("Response text:", response.text)
