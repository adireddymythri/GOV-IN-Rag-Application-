import requests

url='http://127.0.0.1:8000/query'
queries=['What is Bharatmala','Naari Shakthi','budget allocation','transport']
for q in queries:
    r=requests.post(url,json={'query':q})
    print('\nQuery:',q,'Status:',r.status_code)
    try:
        data=r.json()
        print('num_chunks_used:',data.get('num_chunks_used'))
        print('num_sources:',len(data.get('sources',[])))
        for s in data.get('sources',[])[:10]:
            print('-',s)
    except Exception as e:
        print('error',e,r.text[:500])
