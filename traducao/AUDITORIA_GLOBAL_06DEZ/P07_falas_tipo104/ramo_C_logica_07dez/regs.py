import json,sys
r=json.load(open(sys.argv[1]))[0]['res']
for cat in r['categories']:
    if cat['name'].startswith('GPR'):
        d={n:hex(v) for n,v in zip(cat['registerNames'],cat['uintValues'])}
        print(d)
