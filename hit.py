import requests
import uuid
import json
from time import time
import os
request_body = {
    "id": "123sdrf",
    "text": "hi there",
    "scr_lang": "sdf",
    "trg_lang":"fff"
    }


def translation():
    endpoint = "translation"
    PORT = 5001
    host = f'http://localhost:{PORT}/{endpoint}'
    r = requests.post(host, json=request_body)
    
    print(r.json())
    print("status:" , r.status_code)



if __name__ == "__main__":
    t0 = time()
    translation()
    print(time() - t0)
    