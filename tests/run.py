"""Local regression and upgrade runner. See tests/README.md."""
import sys, subprocess, threading, tempfile, shutil, json, zipfile
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
BASE='e71ae575c55afcf0a5e90a7591f2b5febdaa9fe7'
baseline='--baseline' in sys.argv
tmp=tempfile.TemporaryDirectory()
root=Path(tmp.name)
def old(name,rev=BASE):
    return subprocess.check_output(['git','show',rev+':'+name],cwd=ROOT)
def deploy(previous):
    for name in ['index.html','manifest.webmanifest','icon-192.png','icon-512.png','sw.js']:
        (root/name).write_bytes(old(name) if previous else (ROOT/name).read_bytes())
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kw):
        super().__init__(*args,directory=str(root),**kw)
    def log_message(self,*args): pass
    def end_headers(self):
        self.send_header('Cache-Control','no-store')
        super().end_headers()
deploy(baseline)
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%s/'%server.server_port
results=[]
errors=[]
def check(name,ok,detail=''):
    print('PASS' if ok else 'FAIL',len(results)+1,name,detail,flush=True)
    results.append((name,bool(ok)))
w=sync_playwright().start()
b=w.chromium.launch(executable_path=shutil.which('chromium'),args=['--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1'])
print(BASE,b.version,'baseline' if baseline else 'working tree')
def tab(c):
    p=c.new_page()
    p.set_default_timeout(10000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda d:(print('dialog',d.message[:140]),d.accept()))
    p.goto(url)
    ready(p)
    return p
def ready(p):
    p.wait_for_selector('#nav button',state='attached')
    p.wait_for_function('!!db && !!navigator.serviceWorker.controller')
def setup(x=1440,y=900):
    c=b.new_context(viewport=dict(width=x,height=y),has_touch=x<1000,is_mobile=x<1000)
    c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
    return tab(c)
def nav(p,t):
    p.locator('#nav').get_by_text(t,exact=True).click()
def reload(p):
    p.reload()
    ready(p)
def wait(p):
    p.wait_for_function("typeof pendingWrites==='undefined'||(!pendingWrites&&!writing&&!photoReads)")
p=setup()
E=p.evaluate
print('load ms',E('performance.getEntriesByType("navigation")[0].loadEventEnd'))
nav(p,'Settings')
for n,k in [(400,0),(2000,20),(10000,100)]:
    log=E('async()=>{$("stressCount").value='+str(n)+';$("stressPhotos").value='+str(k)+';await stressTest();return $("stressResult").textContent}')
    check('stress '+str(n),'Search counts verified' in log and 'round-trip verified' in log,log)
v=E("""async()=>{
let g={galaxy:'G',region:'R',system:'S'}
window.a={version:1,refs:[],presets:[],records:[{...g,type:'Planet',name:'P',id:'p'},{type:shipType,id:'c',name:'C',siteType:crashKinds[0],parent:'p'},{...g,type:spaceType,name:'O',id:'o',objectType:spaceKinds[0]},{type:toolType,name:'T',id:'t',parent:'p',toolKind:'Rifle',toolSource:'Other'}]}
let out=[]
for(let f of [s=>{},s=>s.version=2,s=>s.records.push(s.records[0]),s=>s.records[1].parent='x',s=>s.records[0].moonParent='p',s=>s.records[1].latitude='99',s=>s.records[2].objectType='?',s=>s.records[3].toolKind='?']){
let s=structuredClone(a);f(s);try{validateArchive(s);out.push('accepted')}catch(e){out.push(e.message)}}
let z=makeZIP(zipEntries(a));window.zz=z
out.push(z.size,JSON.stringify(await readZIP(z))===JSON.stringify(a))
let plan=await masterPlan(state,a);out.push(plan.added,(await masterPlan(plan.next,a)).skipped)
for(let n of [100,1000,5000]){
let s={...a,records:Array.from({length:n},(_,i)=>({...a.records[0],name:'World'+i,id:'p'+i}))}
let t=performance.now();let zip=makeZIP(zipEntries(s));let u=performance.now();validateArchive(await readZIP(zip));let v=performance.now();await masterPlan(state,s);out.push([n,zip.size,u-t,v-u,performance.now()-v,performance.memory.usedJSHeapSize])}
return out}""")
for i,label in enumerate(['minimal v1','future version','duplicate ID','orphan','self parent','coordinates','object type','tool kind']):
    check(label,v[i]=='accepted' if i==0 else v[i].startswith('Invalid archive'),v[i])
check('ZIP equality',v[9],v[8])
check('master add',v[10]==4,v[10])
check('master repeat',v[11]==4,v[11])
print('timings',v[12:])
v=E("""async()=>{
let z=new Uint8Array(await zz.arrayBuffer());z[45]^=1;let err
try{await readZIP(new Blob([z]))}catch(e){err=e.message}
let s=structuredClone(a);for(let r of s.records.slice(1)){r.id+='2';r.notes='distinct';r.navigationHint='second'}
let plan=await masterPlan(a,s)
let m=structuredClone(a);m.records[0].moonParent='p';let why
try{await masterPlan(state,m)}catch(e){why=e.message}
return [err,plan.skipped,why,safePhoto('data:text/plain;base64,QQ=='),archivePhoto('data:image/png;base64,QQ=='),csvCell('=1'),esc('<b>sample</b>')]}""")
check('CRC','damaged' in v[0],v[0])
check('distinct observations',v[1]==1,v[1])
check('master cycle',bool(v[2]),v[2])
check('non-image',not v[3])
check('L1 PNG bytes',not v[4],v[4])
check('CSV',v[5]=="\"'=1\"")
check('HTML',v[6]=='&lt;b&gt;sample&lt;/b&gt;')
q=tab(p.context)
q.get_by_text('+ Space discovery',exact=True).click()
def restore(mode,name,expected):
    nav(p,'Exports')
    p.locator('#importMode').select_option(mode)
    data=E("async name=>{a.records[0].name=name;return Array.from(new Uint8Array(await makeZIP(zipEntries(a)).arrayBuffer()))}",name)
    p.locator('#importFile').set_input_files(dict(name='fixture.zip',mimeType='application/zip',buffer=bytes(data)))
    with p.expect_download():
        p.locator('[onclick="restore()"]').click()
    wait(p)
    names=E('state.records.map(r=>r.name)')
    check(mode,names==[expected,'C','O','T'],names)
restore('replace','P','P')
restore('keep','New','P')
restore('incoming','New','New')
nav(p,'Exports')
with p.expect_download() as dl:p.locator('[onclick="backupZIP()"]').click()
f=zipfile.ZipFile(dl.value.path())
rows=json.loads(f.read('archive.json'))['records']
check('download',f.testzip() is None and rows==E('a.records'),rows)
p.context.set_offline(True)
reload(p)
check('offline',E('state.records.length===4 && document.body.innerText.includes("Offline")'))
p.context.set_offline(False)
q.locator('input[name=name]').first.fill('Second')
wait(q)
reload(p)
check('stale autosave',E('state.records.length===4'),E('[state.records.length,Object.keys(state.drafts||{})]'))
for x,y in [(390,844),(844,390),(1440,900)]:
    r=setup(x,y)
    for t in ['+ Space discovery','+ Multi-tool','+ Crashed ship']:
        action=r.get_by_text(t,exact=True).first
        action.tap() if x<1000 else action.click()
        size=r.evaluate('[innerWidth,document.documentElement.scrollWidth,$("main").innerText.slice(0,40)]')
        check(str(x)+' '+t,size[0]==size[1]==x and t[2:] in size[2],size)
        reload(r)
    r.context.close()
c=b.new_context(service_workers='block')
previous=old('index.html',BASE+'^')
c.route('**/*',lambda r:r.fulfill(body=previous,content_type='text/html') if r.request.url==url else r.abort())
legacy=c.new_page()
legacy.goto(url)
legacy.wait_for_selector('#nav button',state='attached')
z=legacy.evaluate("""async()=>Array.from(new Uint8Array(await makeZIP(zipEntries({...state,records:[{id:'p',type:'Planet',name:'Old'}]})).arrayBuffer()))""")
legacy_result=E("""async z=>{let s=upgrade(validateArchive(await readZIP(new Blob([new Uint8Array(z)]))));return [s.records,s.refs.length]}""",z)
check('previous writer',legacy_result==[[{'id':'p','type':'Planet','name':'Old'}],279],legacy_result)
c.close()
system=E("""async()=>{let s={version:1,records:[{id:'m',name:'System tool',type:toolType,toolKind:'Rifle',toolSource:'Other',galaxy:'G',region:'R',system:'S'}],refs:[],presets:[]};return (await masterPlan(state,await readZIP(makeZIP(zipEntries(s))))).next.records}""")
check('system tool',system[-1]['name']=='System tool',system[-1])
assert len(results)==38
def finish():
    print('Browser errors',errors)
    print('TOTAL',len(results),'PASS',sum(x for _,x in results),'FAIL',[n for n,x in results if not x])
    b.close()
    w.stop()
    server.shutdown()
    tmp.cleanup()
    sys.exit(int(bool(errors or not all(x for _,x in results))))
if baseline or '--original' in sys.argv:finish()
# H1. Continue from the two-tab UI restore above.
check('conflict notice',q.locator('#storageNotice').is_visible())
png=(ROOT/'icon-192.png').read_bytes()
def attach(page):
    page.locator('input[name=photos]').set_input_files(dict(name='synthetic.png',mimeType='image/png',buffer=png))
    page.wait_for_function("Object.values(state.drafts||{}).some(d=>d.pendingPhotos?.length)")
    wait(page)
attach(q)
reload(q)
nav(q,'Recovery')
q.get_by_role('button',name='Resume Second').click()
q.wait_for_selector('#siteForm')
check('recover input and photo',q.evaluate("state.records.length===4 && state.drafts['new-space-discovery'].pendingPhotos.length===1") and q.locator('input[name=name]').input_value()=='Second')
reload(q)
check('resumed draft durable',q.evaluate("state.drafts['new-space-discovery'].name==='Second'"))
check('stale commit refused',E("async()=>!(await commit({...state,records:[]}))"))
reload(p)
check('latest survives commit',E("state.records.length===4 && !!state.drafts['new-space-discovery']"))
E("edit('p')")
p.locator('input[name=name]').fill('Edited planet')
wait(p)
q.evaluate("edit('p')")
q.locator('input[name=name]').fill('Competing edit')
wait(q)
reload(q)
check('regular edit retained',q.evaluate("state.drafts.p.name==='Edited planet'"))
nav(q,'Recovery')
q.get_by_role('button',name='Resume Competing edit').click()
q.wait_for_selector('#reg')
check('conflicting edit resumable',q.locator('input[name=name]').input_value()=='Competing edit')
q.locator('#discardDraft').click()
wait(q)
reload(q)
check('discard isolated',q.evaluate("!state.drafts.p && !!state.drafts['new-space-discovery']"))
p.context.close()

p=setup()
E=p.evaluate
# M1. Every route must enforce the same active graph. Historical rows may be detached.
graph=E("""async()=>{
 const host={id:'h',name:'Host',type:'Planet',body:'Planet',galaxy:'G',region:'R',system:'S'};
 const moon={...host,id:'m',body:'Moon',moonParent:'h',name:'Moon'};
 const child={id:'f',name:'Plant',type:'Flora',parent:'m'};
 window.fixture={version:1,refs:[],presets:[],records:[child,moon,host]};
 let out=[];
 for(const rows of [[child,moon,host],[moon,{...host,body:'Moon',moonParent:'m'}],[moon,{...host,body:'Moon'}],[moon,{...host,system:'Other'}],[{...moon,body:'Planet'},host],[{...child,parent:'x'},host],[{...child,moonParent:'h'},moon,host],[{...host,parent:'m'},moon],[{...moon,moonParent:'f'},child,host]]){
  let a={...fixture,records:rows},valid=true,planned=true;
  try{validateArchive(a)}catch(e){valid=false}
  try{await masterPlan(state,a)}catch(e){planned=false}
  out.push([valid,planned]);
 }
 return out}""")
for i,label in enumerate(['moon with flora','cycle','moon host','wrong system','nonmoon link','missing world','lunar flora','planet parent field','flora host']):
    check(label,graph[i]==[i==0,i==0],graph[i])
check('commit graph guard',E("async()=>!(await commit({...state,records:[fixture.records[0]]}))"))
E("""commit({...state,records:fixture.records,trash:[{...fixture.records[1],id:'trash',moonParent:'m'}],history:[{at:'now',record:{...fixture.records[2],body:'Moon'}}]})""")
E('recover(0)')
E('revert(0)')
reload(p)
check('trash restore blocked',E("state.trash.length===1 && state.records.length===3"))
check('history revert blocked',E("state.records.find(r=>r.id==='h').body==='Planet'"))
nav(p,'Settings')
E('integrityCheck()')
check('integrity valid graph',E("$('integrityResult').textContent.includes('No structural issues')"))
# H2. Parent decisions precede child resolution, even for reversed input order.
v=E("""async()=>{
 const [child,moon,host]=state.records,photo=document.querySelector('.imperialCrest').src;
 const src={version:1,presets:[],refs:[{...state.refs[0],name:'Test Weather'}],
 records:[{...child,id:'f2',parent:'m2'},{...moon,id:'m2',moonParent:'h2'},{...host,id:'h2',notes:'Other'}]};
 let plan=await masterPlan(state,src,async(r,m)=>r.id==='h2'?'h':null);
 let retry=await masterPlan(plan.next,src,async(r,m)=>r.id==='h2'?'h':null);
 const collision={...src,records:[{...child,photos:[photo]},moon,{...host,name:'Alternative'}]};
 let both=await masterPlan(state,collision),again=await masterPlan(both.next,collision);
 const extra=both.next.records.slice(3);
 return [plan.next.records.find(x=>x.id==='m2').moonParent,plan.next.records.find(x=>x.id==='f2').parent,
 plan.refsAdded,retry.added,retry.refsAdded,extra.length,extra[2].parent===extra[1].id&&extra[1].moonParent===extra[0].id,
 extra[2].photos[0]===photo,again.added,again.skipped]}""")
for label,a,bv in zip(['parent remap','child remap','weather ID collision','repeat records','repeat refs','same ID copies','copied parent chain','photo retained','collision repeat','collision exact skips'],v,['h','m2',1,0,0,3,True,True,0,3]):
    check(label,a==bv,a)
nav(p,'Settings')
data=bytes(E("""async()=>Array.from(new Uint8Array(await makeZIP(zipEntries({version:1,refs:[],presets:[],records:[{...state.records[2],id:'alt',notes:'Field difference'}]})).arrayBuffer()))"""))
def local():
    p.locator("#masterFile").set_input_files(dict(name="local.zip",mimeType="application/zip",buffer=data))
    p.locator('#masterLocal').click()
    p.wait_for_selector('dialog')
def choose(label):
    p.locator('dialog').get_by_text(label,exact=True).click()
    p.wait_for_function('!masterBusy')
local()
check('review differences','Field difference' in p.locator('dialog').inner_text())
choose('Cancel import')
check('cancel intact',E('state.records.length===3'))
local()
choose('Use existing h')
check('explicit link',E('state.records.length===3'))
local()
choose('Keep both')
check('keep both UI',E("state.records.some(x=>x.id==='alt'&&x.notes==='Field difference')"))
reload(p)
check('master persisted',E('state.records.length===4'))
p.context.close()
# Additional persistence routes, blocked validation, and real registration submit.
p=setup()
E=p.evaluate
E('registerStellar()')
E("""()=>{for(const [k,v] of Object.entries({galaxy:'Test',region:'Region',system:'Star'})){$('stellarForm').elements[k].value=v}}""")
p.locator('[name=notes]').fill('Unfinished stellar metadata')
wait(p)
reload(p)
nav(p,'Recovery')
p.get_by_text('Reopen Star',exact=True).click()
check('stellar draft fields',E("$('stellarForm').elements.notes.value==='Unfinished stellar metadata' && $('stellarForm').elements.system.value==='Star'"))
check('stellar selector restored',E('document.querySelector("[data-flex=system]").value==="Star"'))
p.locator('#stellarForm button[type=submit]').click()
wait(p)
reload(p)
check('stellar save',E("state.systems?.[0]?.system==='Star'"))
E("weatherReferenceForm(-1)")
p.locator('[name=description]').fill('Synthetic weather')
wait(p)
reload(p)
nav(p,'Recovery')
p.get_by_text('Reopen Synthetic weather',exact=True).click()
check('weather fields restored',p.locator('[name=description]').input_value()=='Synthetic weather')
reload(p)
q=tab(p.context)
p.get_by_text('+ Space discovery',exact=True).click()
p.locator('[name=name]').fill('Orbit')
E("""()=>{for(const [k,v] of Object.entries({galaxy:'Test',region:'Region',system:'Star'})){
const el=$('siteForm').elements[k];el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}}""")
p.locator('[name=objectType]').select_option(label='Space station')
attach(p)
p.locator('#siteForm button[type=submit]').click()
wait(p)
reload(p)
check('submit pending photo',E("state.records[0]?.name==='Orbit' && state.records[0].photos.length===1 && !state.drafts['new-space-discovery']"))
check('stale references blocked',q.evaluate("async()=>!(await storeReferences([]))"))
reload(q)
check('stale references retained',q.evaluate("state.refs.length>0 && state.records.length===1"))
E("edit(state.records[0].id)")
p.locator('[name=name]').fill('In progress')
wait(p)
E("removeRecord(state.records[0].id)")
reload(p)
check('deleted edit retains draft',E("state.trash?.length===1 && state.drafts[state.trash[0].id].name==='In progress'"))
E("recover(0)")
reload(p)
check('recovered edit and photo',E("state.records[0].photos.length===1 && state.drafts[state.records[0].id].name==='In progress'"))
check('schema after recovery',E("async()=>!!validateArchive(await readZIP(makeZIP(zipEntries(state))))"))
q.evaluate("save().catch(e=>e.message)")
reload(p)
check('direct stale save',E("state.records.length===1"))
p.context.close()

# Simulated failed transaction and burst autosaves.
p=setup()
E=p.evaluate
p.get_by_text('+ Multi-tool',exact=True).click()
p.locator('input[name=name]').press_sequentially('Burst typing')
wait(p)
reload(p)
check('ordered burst',E("state.drafts['new-multi-tool'].name==='Burst typing'"))
E("""()=>{let original=IDBObjectStore.prototype.put;
IDBObjectStore.prototype.put=function(v,k){if(k==='state'){IDBObjectStore.prototype.put=original;throw new DOMException('Quota test','QuotaExceededError')}return original.apply(this,arguments)}}""")
check('failed write refused',E("async()=>!(await commit({...state,records:[{type:'Planet',name:'Unsaved',id:'u'}]}))"))
with p.expect_download() as dl:p.get_by_text('Export unsaved JSON').click()
check('failed write export',json.loads(dl.value.path().read_text())['records'][0]['name']=='Unsaved')
reload(p)
check('aborted state intact',E("!state.records.length && state.drafts['new-multi-tool'].name==='Burst typing'"))
p.context.close()

# Upgrade a real installed v1.0.8 SW while another old writer is open.
deploy(True)
p=setup()
E=p.evaluate
check('old shell',E("document.body.innerText.includes('v1.0.8')"))
E("commit({...state,records:[{id:'old',name:'Old planet',type:'Planet'}]})")
p.get_by_text('+ Space discovery',exact=True).click()
p.locator('input[name=name]').fill('Upgrade draft')
attach(p)
p.wait_for_function("document.querySelector('#siteDraftStatus').textContent.includes('saved locally')")
q=tab(p.context)
reload(p)
check('legacy pending photo durable',E("state.drafts['new-space-discovery'].pendingPhotos.length===1"))
before=E("JSON.stringify([state.records,state.drafts])")
nav(p,'Exports')
with p.expect_download() as dl:p.locator('[onclick="backupZIP()"]').click()
oldzip=dl.value.path().read_bytes()
deploy(False)
p.locator('#pwaCheck').click()
p.wait_for_selector('#pwaUpdate',state='visible',timeout=20000)
check('update offered',E("document.body.innerText.includes('v1.0.8')"))
p.locator('#pwaUpdate').click()
p.wait_for_function("document.body.innerText.includes('v1.0.9')")
p.wait_for_selector('#storageNotice')
check('upgrade waits for old tab','older GEA' in p.locator('#storageNotice').inner_text())
q.close()
ready(p)
check('migrated v2 with old data',E('db.version')==2 and E("JSON.stringify([state.records,state.drafts])")==before)
keys=E('caches.keys()')
check('cache cleanup',len(keys)==1 and keys[0].endswith('v1.0.9'),keys)
p.context.set_offline(True)
reload(p)
check('offline upgraded draft',E("JSON.stringify([state.records,state.drafts])")==before and E("document.body.innerText.includes('v1.0.9')"))
nav(p,'Recovery')
p.get_by_role('button',name='Resume',exact=True).click()
check('upgraded UI resume',p.locator('input[name=name]').input_value()=='Upgrade draft')
p.context.close()
# Personal backup from the actual old writer, restored in a separate profile.
p=setup()
E=p.evaluate
q=tab(p.context)
def load_old(page):
    nav(page,'Exports')
    page.locator('#importFile').set_input_files(dict(name='old.zip',mimeType='application/zip',buffer=oldzip))
    page.locator('#importMode').select_option('replace')
    with page.expect_download():page.locator('[onclick="restore()"]').click()
    wait(page)
load_old(p)
reload(p)
check('v1.0.8 ZIP records and draft photo',E('JSON.stringify([state.records,state.drafts])')==before)
E("commit({...state,records:[...state.records,{id:'more',type:'Planet',name:'New world'}]})")
load_old(q)
check('stale restore warning',q.locator('#storageNotice').is_visible())
reload(p)
check('stale restore preserves newer record',E("state.records.length===2 && state.records[1].id==='more'"))
finish()
