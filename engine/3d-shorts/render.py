import json,sys,os,base64,subprocess,time
import numpy as np,soundfile as sf
from playwright.sync_api import sync_playwright as P
V=json.load(open(os.environ['SC']));GAP=.22;FPS=30
def me(v,s):
    l=v['lines'][s['i']];return dict(brand=v['brand'],src=v['src'],look=v.get('look',''),chap=l[2] if len(l)>2 else '',tag=l[3] if len(l)>3 else '') if 'src' in v else None
def plan(v):
    out=[];t=0
    for i,l in enumerate(v['lines']):
        x,sr=sf.read(f"a/{v['id']}/{i}.wav");h=240;e=np.array([np.sqrt((x[j:j+h]**2).mean()) for j in range(0,len(x)-h,h)]);on=np.where(e>.012)[0];a=max(0,on[0]*h-1200);b=min(len(x),on[-1]*h+2400);x=x[a:b]
        pre=.12;dur=round((pre+len(x)/sr+(GAP if i<len(v["lines"])-1 else .9))*FPS)/FPS
        out.append(dict(i=i,line=l[1],dur=dur,s0=pre+.05,s1=pre+len(x)/sr-.1,start=t,x=x));t+=dur
    return out,t
def page(p):
    b=p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport=dict(width=1920,height=1920));g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:m.type=='error' and print(m.text));g.goto('http://localhost:8123/page.html?s='+os.environ.get('SCENES','scenes4.js')+'&fmt='+os.environ.get('FMT',''));g.wait_for_function('window.ok',timeout=30000);return g
if __name__=='__main__':
  with P() as p:
    g=page(p)
    if sys.argv[1]=='still':
        os.makedirs('st',exist_ok=True)
        for v in V:
            pl,T=plan(v);print(v['id'],round(T,1))
            for s in pl:
                if len(sys.argv)>2 and f"{v['id'][0]}{s['i']}" not in sys.argv[2:]:continue
                try:
                    g.evaluate('a=>{load(...a)}',[v['id'],s['i'],s['line'],s['dur'],s['s0'],s['s1'],me(v,s)])
                    for k,f in enumerate((.45,.86)):
                        t0=time.time();d=g.evaluate('a=>frame(...a)',[s['dur']*f,s['start']+s['dur']*f,T]);open(f"st/{v['id'][0]}{s['i']}{k}.jpg",'wb').write(base64.b64decode(d))
                except Exception as e:print('FAIL',v['id'],s['i'],str(e)[:300])
        print('frame s',time.time()-t0)
    else:
        for n in sys.argv[1:]:
            v=[v for v in V if v['id'][0]==n][0];pl,T=plan(v);os.makedirs('o',exist_ok=True)
            if os.environ.get('REV'):pl=pl[::-1]
            W=os.environ.get('PART')
            if W:a,b=map(int,W.split('/'));pl=[s for s in pl if s['i']%b==a]
            for s in pl:
                f=f"o/{n}{s['i']}.mp4"
                if os.path.exists(f):continue
                g.evaluate('a=>{load(...a)}',[v['id'],s['i'],s['line'],s['dur'],s['s0'],s['s1'],me(v,s)])
                q=subprocess.Popen(f"ffmpeg -y -loglevel error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -r 30 o/tmp{n}_{os.getpid()}.mp4".split(),stdin=subprocess.PIPE)
                for k in range(round(s['dur']*FPS)):
                    t=k/FPS;q.stdin.write(base64.b64decode(g.evaluate('a=>frame(...a)',[t,s['start']+t,T])))
                q.stdin.close()
                if q.wait()==0:os.rename(f'o/tmp{n}_{os.getpid()}.mp4',f);print('done',f,time.strftime('%H:%M:%S'),flush=True)
