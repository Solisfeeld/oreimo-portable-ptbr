import json,sys
r=json.load(open(sys.argv[1]))[0]['res']
for l in r['lines']:
    print(hex(l['address']), l.get('name',''), l.get('params',''), ('<'+l.get('function','')+'>') if l.get('function') else '')
