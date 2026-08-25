import json

import requests

def call_ollama_model(nodel.prompt,stream=False):
    url=f"http://127.0.0.1:11434/api/generate"
    params={'model':model,
            'prompt':prompt,
            'stream':stream


    }

    payload=json.dumps(params)
    response=requests.post(url,data=payload,headers={'Content-Type':'application/json'})
    if response.status_code!=200:
        return 'ERROR'
    else:
        return response.json