import requests
import uuid
import json
from time import time
import os
port = os.environ.get("PORT", 6050)

request_body = {
    "id": "123sdrf",
    "text": "مرحبا.اهلا",
    "scr_lang": "ar",
    "trg_lang":"en"
    }


def translation():
    endpoint = "translation"
    PORT = port
    host = f'http://localhost:{PORT}/{endpoint}'
    r = requests.post(host, json=request_body)
    
    print(r.json())
    print("status:" , r.status_code)



if __name__ == "__main__":
    t0 = time()
    translation()
    print(time() - t0)
    