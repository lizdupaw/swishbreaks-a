import re,base64,glob,sys
src,out=sys.argv[1],sys.argv[2]
t=open(src).read()
t=t.replace('LOGO_SVG',open('logo.svgfrag').read())
t=re.sub(r'src="ASSET\(who-reel\.mp4\)"','data-v',t)
i=t.index('<script>')+len('<script>')
t=t[:i]+"\nconst VID='ASSET(who-reel.mp4)';document.querySelectorAll('video[data-v]').forEach(v=>{v.src=VID;});\n"+t[i:]
roots=['/home/user/swishbreaks-a/assets','/tmp/claude-0/s/536586728522/scratchpad/b-src/assets']
mime={'jpg':'image/jpeg','webp':'image/webp','mp4':'video/mp4','png':'image/png'};cache={}
def rep(m):
    n=m.group(1)
    if n not in cache:
        p=next(h[0] for r in roots for h in [glob.glob(r+'/**/'+n,recursive=True)] if h)
        cache[n]='data:%s;base64,%s'%(mime[n.rsplit('.',1)[1]],base64.b64encode(open(p,'rb').read()).decode())
    return cache[n]
open(out,'w').write(re.sub(r'ASSET\(([^)]+)\)',rep,t))
