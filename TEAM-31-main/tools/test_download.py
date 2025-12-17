import requests, urllib.parse

files = [
    'Annual Report 2024-25 (English).pdf',
    'budget_speech(2023-2024).pdf',
    'SDG_India_Index_2023-24.pdf',
    'nonexistent.pdf'
]

for f in files:
    url = 'http://127.0.0.1:8000/download/' + urllib.parse.quote(f)
    try:
        r = requests.get(url, timeout=10)
        print(f, r.status_code, r.headers.get('content-type'))
        if r.status_code != 200:
            try:
                print('detail:', r.json())
            except Exception:
                print('text:', r.text[:200])
        else:
            print('content-length:', len(r.content))
    except Exception as e:
        print('error', f, e)
