import requests

url = "https://api.ocr.space/parse/image"

payload = {
    'apikey': 'helloworld',
    'language': 'eng',
    'isOverlayRequired': False
}

with open("page_2_clear.png", 'rb') as f:
    files = {'file': f}
    response = requests.post(url, data=payload, files=files)
    if response.status_code == 200:
        res_json = response.json()
        if 'ParsedResults' in res_json:
            text = res_json['ParsedResults'][0].get('ParsedText', '')
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            for idx, line in enumerate(lines):
                print(f"{idx}: {line}")
        else:
            print("Response:", res_json)
    else:
        print("Status:", response.status_code, "Text:", response.text)
