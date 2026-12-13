import re,os,json,shutil,zipfile
R=os.path.dirname(os.path.abspath(__file__));O=os.path.abspath(os.path.join(R,'..'));BASE=os.environ.get('GAUG_BASE','/')
VERS=[{'id':'v1.0.1','tag':'Latest'},
      {'id':'v1','tag':'','note':'These v1 pages currently reproduce the v1.0.1 reference. Differences specific to v1 have not been documented yet.'}]
LATEST=VERS[0]['id']
for n in ['syntax','downloads']+[v['id'] for v in VERS]: shutil.rmtree(os.path.join(O,n),ignore_errors=True)
for n in ['index.html','404.html','search.json','style.css','site.js']:
    try: os.remove(os.path.join(O,n))
    except OSError: pass
src=open(R+'/docs.html').read()
secs={i:(t,b.strip()) for i,t,b in re.findall(r'<section id="(\w+)" data-t="([^"]+)">(.*?)</section>',src,re.S)}
slug={'flow':'control-flow'}
order=['types','variables','operators','flow','functions','classes','modules','errors','async','runtime']
st=secs['start'][1];a=st.index('<h2>Quick start</h2>');b=st.index('<h2>Running programs</h2>')
head,qs,run=st[:a],st[a:b],st[b:]
syntax='''<h1>Syntax</h1>
<p class="lead">A quick tour of Gaug’s shape. This page applies to every version; the reference links point to @V@.</p>
<ul><li>Statements end with <code>;</code>. Blocks use <code>-&gt; ( ... )</code>.</li>
<li><code>#</code> starts a comment; <code>## ... ##</code> is a block comment. A <code>#!</code> shebang line is ignored.</li>
<li>Dicts use <code>d&lt;"key"&gt;</code> or <code>d.name</code>; <code>d["key"]</code> is a parse error.</li></ul>
<pre><code>var name = "World";               # variable
const pi = 3.14159;               # constant
var score: int = 42;              # annotated

func greet(who: string) -&gt; (
    return "Hello, {who}";         # interpolation
) &gt;&gt;&gt; string;

if (score &gt;= 50) -&gt; ( print("half"); ) else -&gt; ( print("low"); );
for i in 0..10 -&gt; ( print(i); );
var port = attempt config.getPort() except (e) -&gt; ( 8080 );</code></pre>
<div class="tw"><table><tr><th>Construct</th><th>Reference</th></tr>
<tr><td>Literals, strings, numbers</td><td><a href="/@V@/types/">Values and types</a></td></tr>
<tr><td><code>var</code>, <code>const</code>, annotations, <code>pull</code></td><td><a href="/@V@/variables/">Variables and annotations</a></td></tr>
<tr><td>Operators, indexing, dict literals</td><td><a href="/@V@/operators/">Operators</a></td></tr>
<tr><td><code>if</code>, <code>switch</code>, loops</td><td><a href="/@V@/control-flow/">Control flow and loops</a></td></tr>
<tr><td><code>func</code>, closures</td><td><a href="/@V@/functions/">Functions</a></td></tr>
<tr><td><code>class</code>, <code>cmethod</code></td><td><a href="/@V@/classes/">Classes</a></td></tr>
<tr><td><code>get</code>, <code>export</code></td><td><a href="/@V@/modules/">Modules and packages</a></td></tr>
<tr><td><code>attempt</code>, <code>defer</code>, <code>with</code></td><td><a href="/@V@/errors/">Errors and resources</a></td></tr>
<tr><td><code>async</code>, <code>await</code>, <code>yield</code></td><td><a href="/@V@/async/">Async and threads</a></td></tr></table></div>'''.replace('@V@',LATEST)
vl=''.join('<a href="/%s/"><span>Gaug %s</span><span>%s</span></a>'%(v['id'],v['id'],v['tag']) for v in VERS)
home=head+qs+'<h2>Install</h2><p>Download Gaug from the <a href="/%s/installation/">installation page</a>.</p>'%LATEST+'<h2>Documentation versions</h2><div class="vl">'+vl+'</div><p>Language-wide topics such as <a href="/syntax/">syntax</a> live outside the versions. Everything else is documented per version.</p>'
general=[('','Home',home),('syntax','Syntax',syntax)]
import hashlib
PLAT=['Windows','Linux','macOS','Zip archive','Other']
def plat(n):
    l=n.lower()
    for k,p in (('win','Windows'),('linux','Linux'),('mac','macOS'),('darwin','macOS'),('osx','macOS')):
        if k in l: return p
    for e,p in (('.exe','Windows'),('.msi','Windows'),('.dmg','macOS'),('.pkg','macOS'),('.deb','Linux'),('.rpm','Linux'),('.appimage','Linux'),('.tar.gz','Linux'),('.tgz','Linux'),('.tar.xz','Linux'),('.sh','Linux'),('.zip','Zip archive'),('.7z','Zip archive')):
        if l.endswith(e): return p
    return 'Other'
def hs(n):
    for u in ('B','KB','MB','GB'):
        if n<1024 or u=='GB': return ('%d %s'%(n,u)) if u=='B' else '%.1f %s'%(n,u)
        n/=1024
def install_body(v):
    d=os.path.join(R,'downloads',v);mf=os.path.join(R,'downloads','installs.json')
    man=json.load(open(mf)).get(v,{}) if os.path.exists(mf) else {}
    files=sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d,f)) and not f.startswith('.')) if os.path.isdir(d) else []
    b='<h1>Install Gaug %s</h1>'%v
    if not files: return b+'<p class="lead">Installers for Gaug %s are not available yet.</p>'%v
    os.makedirs(os.path.join(O,'downloads',v),exist_ok=True)
    g={}
    for f in files:
        p=os.path.join(d,f);shutil.copy(p,os.path.join(O,'downloads',v,f))
        h=hashlib.sha256()
        with open(p,'rb') as fh:
            for c in iter(lambda:fh.read(1<<20),b''):h.update(c)
        m=man.get(f,{});pl=m.get('platform') or plat(f)
        g.setdefault(pl,[]).append('<tr><td><a href="/downloads/%s/%s" download>%s</a>%s</td><td>%s</td><td>%s</td><td><code>%s</code></td></tr>'%(v,f,f,'<span class="nt">%s</span>'%m['note'] if m.get('note') else '',m.get('label',''),hs(os.path.getsize(p)),h.hexdigest()))
    b+='<p class="lead">Choose the download that matches your system.</p>'
    for pl in sorted(g,key=lambda x:(PLAT.index(x) if x in PLAT else 9,x)):
        b+='<h2>%s</h2><div class="tw dl"><table><tr><th>File</th><th>Details</th><th>Size</th><th>SHA-256</th></tr>%s</table></div>'%(pl,''.join(g[pl]))
    b+='<h2 class="pf">Verify a download</h2><p>Compare the SHA-256 value above with your file. Run <code>sha256sum FILE</code> on Linux, <code>shasum -a 256 FILE</code> on macOS, or <code>certutil -hashfile FILE SHA256</code> on Windows.</p>'
    b+='<h2 class="pf">Run your first script</h2><pre><code># main.gaug\nprint("Hello World!");</code></pre><pre><code>&gt; gaug.exe main.gaug\nHello World!</code></pre>'
    return b
def vpages(v):
    out=[]
    topics='<li><a href="/%s/installation/">Installation</a></li>'%v+''.join('<li><a href="/%s/%s/">%s</a></li>'%(v,slug.get(i,i),secs[i][0]) for i in order)
    ov='<h1>Gaug %s</h1><p class="lead">Reference for Gaug %s. Pick a topic from the navigation.</p><ul>%s</ul>%s'%(v,v,topics,run)
    out.append(('','Overview',ov))
    out.append(('installation','Installation',install_body(v)))
    for i in order: out.append((slug.get(i,i),secs[i][0],secs[i][1]))
    res=[]
    for s,t,body in out:
        f=os.path.join(R,'content',v,(s or 'index')+'.html')
        if os.path.exists(f): body=open(f).read()
        res.append((s,t,body))
    return res
VP={v['id']:vpages(v['id']) for v in VERS}
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%238c8c90'/%3E%3Crect x='8' y='8' width='16' height='16' fill='%23b9b9bd'/%3E%3C/svg%3E"
logo='<svg viewBox="0 0 32 32" role="img" aria-label="Temporary Gaug icon"><title>Temporary icon, replaced when the Gaug icon is finished</title><rect width="32" height="32" fill="#8c8c90"/><rect x="8" y="8" width="16" height="16" fill="#b9b9bd"/><rect x="14" y="14" width="10" height="4" fill="#8c8c90"/></svg>'
def rel(h,cur):
    if cur=='/404/': pre=root=BASE
    else:
        pre=('../'*len([x for x in cur.split('/') if x])) or './';root=pre
    h=re.sub(r'(href|src)="/(?!/)',lambda m:'%s="%s'%(m.group(1),pre),h)
    return h.replace('<body','<body data-root="%s"'%root,1)
def page(title,body,cur,*a,**k): return rel(_page(title,body,cur,*a,**k),cur)
def _page(title,body,cur,ver=None,slg='',pn='',gen=False):
    g=ver or LATEST
    nav='<div class="grp">General</div>'+''.join('<a href="%s"%s>%s</a>'%('/'+s+'/' if s else '/',' aria-current="page"' if '/'+(s+'/' if s else '')==cur else '',t) for s,t,_ in general)
    nav+='<div class="grp">Gaug %s</div>'%g+''.join('<a href="/%s/%s"%s>%s</a>'%(g,s+'/' if s else '',' aria-current="page"' if cur=='/%s/%s'%(g,s+'/' if s else '') else '',t) for s,t,_ in VP[g])
    opts=''.join('<option value="%s"%s>Gaug %s%s</option>'%(v['id'],' selected' if v['id']==g else '',v['id'],' (latest)' if v['id']==LATEST else '') for v in VERS)
    note=next((v.get('note') for v in VERS if v['id']==ver),None)
    banner='<p class="banner">%s</p>'%note if note and slg!='installation' else ''
    full=title+' | '+('Gaug %s '%ver if ver else 'Gaug ')+'Documentation' if title not in('Home',) else 'Gaug Documentation'
    return '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title><meta name="description" content="Gaug documentation: %s.">
<link rel="icon" href="%s"><link rel="stylesheet" href="/style.css">
<script>try{var t=localStorage.getItem("gaug-theme");if(t)document.documentElement.dataset.theme=t}catch(e){}</script>
</head><body%s>
<header><a class="brand" href="/">%sGaug</a><select id="ver" aria-label="Documentation version">%s</select><input id="q" type="search" placeholder="Search the docs" aria-label="Search the docs" autocomplete="off"><button id="th" type="button">Theme</button></header>
<div class="wrap"><nav id="nav" aria-label="Documentation">%s</nav><main>%s%s%s</main></div>
<footer aria-hidden="true">Gaug</footer><script src="/site.js"></script></body></html>'''%(full,title.lower(),icon,' data-ver="%s" data-slug="%s"'%(ver,slg) if ver else '',logo,opts,nav,banner,body,pn)
idx=[]
def write(url,html,body):
    d=os.path.join(O,url.strip('/'));os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w').write(html)
    idx.append({'u':url,'x':re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',body)).lower()})
def pnav(lst,pre):
    r=[]
    for n,(s,t,b) in enumerate(lst):
        u=lambda x:pre+(x+'/' if x else '')
        p='<div class="pn">'+('<a href="%s">&larr; %s</a>'%(u(lst[n-1][0]),lst[n-1][1]) if n else '<span></span>')+('<a href="%s">%s &rarr;</a>'%(u(lst[n+1][0]),lst[n+1][1]) if n+1<len(lst) else '')+'</div>'
        r.append(p)
    return r
for (s,t,b),pn in zip(general,pnav(general,'/')):
    u='/'+(s+'/' if s else '');write(u,page(t,b,u,pn=pn),b)
for v in VERS:
    vid=v['id']
    for (s,t,b),pn in zip(VP[vid],pnav(VP[vid],'/%s/'%vid)):
        u='/%s/%s'%(vid,s+'/' if s else '');write(u,page(t,b,u,vid,s,pn),b)
open(O+'/404.html','w').write(page('Page not found','<h1>Page not found</h1><p class="lead">That page does not exist. Try the <a href="/">home page</a> or pick a page from the navigation.</p>','/404/'))
json.dump(idx,open(O+'/search.json','w'))
shutil.copy(R+'/style.css',O+'/style.css');shutil.copy(R+'/site.js',O+'/site.js')
if __name__=='__main__':
    z='/mnt/user-data/outputs/gaug-docs-site.zip'
    with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as zf:
        for r,ds,fs in os.walk(O):
            ds[:]=[d for d in ds if d not in('__pycache__','.git')]
            for f in fs:
                p=os.path.join(r,f);zf.write(p,os.path.relpath(p,O))
