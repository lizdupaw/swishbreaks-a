# Builds swish-homepage-c2.html: one self-contained file with every asset inlined (for previews / sending).
import re,base64,os,json
t=open('index.html').read()
mime={'jpg':'image/jpeg','webp':'image/webp','mp4':'video/mp4','png':'image/png','svg':'image/svg+xml'}
def uri(p):return 'data:%s;base64,%s'%(mime[p.rsplit('.',1)[1]],base64.b64encode(open(p,'rb').read()).decode())
# dynamic template paths -> lookup
t=re.sub(r"assets/(\w+)/\$\{([^}]+)\}([\w.]*)",lambda m:"${A('assets/%s/'+(%s)+'%s')}"%(m.group(1),m.group(2),m.group(3)),t)
dyn=sorted({d for d in re.findall(r"A\('assets/(\w+)/'",t)})
M={}
for d in dyn:
  for f in os.listdir('assets/'+d):M['assets/%s/%s'%(d,f)]=uri('assets/%s/%s'%(d,f))
# static paths
t=re.sub(r"assets/[\w./-]+\.(?:jpg|webp|mp4|png|svg)",lambda m:M.get(m.group(0)) or uri(m.group(0)),t)
js="<script>const __A=%s;function A(p){return __A[p]||p;}</script>"%json.dumps(M)
t=t.replace('</head>',js+'</head>',1)
assert 'assets/' not in re.sub(r"A\('assets/|\"assets/[^\"]*\":",'',re.sub(r"data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+",'',t)), re.findall(r'.{30}assets/.{30}',t)[:5]
open('swish-homepage-c2.html','w').write(t)
print(len(t)//1024//1024,'MB')
