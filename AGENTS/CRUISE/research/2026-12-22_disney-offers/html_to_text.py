import sys,re,html
h=open(sys.argv[1],encoding='utf8').read()
h=re.sub(r'(?s)<(script|style)\b.*?</\1>',' ',h)
h=h.replace('<strong>','').replace('</strong>','')if 0 else h
t=re.sub(r'<[^>]+>','',h) if 0 else re.sub(r'</?(?:a|strong|em|b|i|span)\b[^>]*>','',h)
t=re.sub(r'<[^>]+>','\n',t)
t=html.unescape(t).replace('\xa0',' ')
t=re.sub(r'\s+',' ',t)
open(sys.argv[2],'w').write(t)
print(len(t), t.count(' @ '), t.count('@'))
