import requests
import json
import time

url = "https://api.ocr.space/parse/image"

payload = {
    'apikey': 'helloworld',
    'language': 'eng',
    'isOverlayRequired': False
}

for i in range(1, 6):
    filename = f"page_{i}.png"
    print(f"Sending {filename}...")
    with open(filename, 'rb') as f:
        files = {'file': f}
        response = requests.post(url, data=payload, files=files)
        if response.status_code == 200:
            res_json = response.json()
            if 'ParsedResults' in res_json:
                text = res_json['ParsedResults'][0].get('ParsedText', '')
                out_filename = f"page_{i}_ocr.txt"
                with open(out_filename, 'w', encoding='utf-8') as out_f:
                    out_f.write(text)
                print(f"Saved {out_filename}")
            else:
                print(f"Error in response for {filename}: {res_json}")
        else:
            print(f"Error {response.status_code} for {filename}: {response.text}")
    time.sleep(1) # delay to avoid rate limits
