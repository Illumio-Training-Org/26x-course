#!/usr/bin/env python3
"""26.x Change Control - the Change Control tab (port 8080).

The record lives in a git repo (the private GitHub repo
Illumio-Training-Org/26x-change-control), cloned to REPO at boot.
One JSON file per entry in changes/, so two people saving at the same
time never edit the same file. Every save: fetch, reset to origin, write
the pending entries, rebuild CHANGELOG.md, commit, push. Entries that
could not be pushed stay in PENDING (on disk) and are retried every 30 s,
so a GitHub outage never loses an entry.
"""
import json, os, re, secrets, subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

REPO = os.environ.get('CC_REPO_DIR', '/root/change-control')
PENDING = os.environ.get('CC_PENDING', '/root/.cc-pending.json')
PORT = int(os.environ.get('CC_PORT', '8080'))
BRANCH = 'main'
TRACKS = ['! 26.x Lab', '! 26.x L1-L2', '! 26.x Foundation Exam', '! 26.x Select Exam',
          '! 26.x System PCE', '! 26.x Test: Template', '! 26.x Test: Foundation Exam (ES/EN)',
          '! 26.x Test: Foundation Exam (PT-BR/EN)', '! 26.x Test: Select Exam (ES/EN)',
          '! 26.x Test: Select Exam (PT-BR/EN)', '! 26.x - Change Control', 'All 26.x tracks']

lock = threading.Lock()
state = {'last_ok': '', 'error': '', 'last_fetch': 0.0}


def now():
    return time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())


def git(*args):
    r = subprocess.run(['git', '-C', REPO] + list(args), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        lines = (r.stderr or r.stdout).strip().splitlines()
        fatal = [l for l in lines if l.startswith(('fatal:', 'error:', 'ERROR:'))]
        msg = (fatal or lines or ['failed'])[0]
        # never show a token from an https remote URL on the page
        raise RuntimeError('git %s: %s' % (args[0], re.sub(r'://[^@/\s]+@', '://***@', msg)))
    return r.stdout


def load_pending():
    try:
        with open(PENDING) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_pending(p):
    tmp = PENDING + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(p, f)
    os.replace(tmp, PENDING)


def repo_entries():
    out = {}
    d = os.path.join(REPO, 'changes')
    for n in os.listdir(d) if os.path.isdir(d) else []:
        if n.endswith('.json'):
            try:
                with open(os.path.join(d, n)) as f:
                    e = json.load(f)
                out[e['id']] = e
            except (OSError, ValueError, KeyError):
                pass
    return out


def all_entries():
    e = repo_entries()
    e.update(load_pending())           # not-yet-pushed edits win
    return sorted(e.values(), key=lambda x: x.get('created', ''), reverse=True)


def cell(s):
    return (s or '').replace('|', '/').replace('\n', ' ').strip()


def changelog(entries):
    reqs = [e for e in entries if e['type'] == 'request']
    made = [e for e in entries if e['type'] == 'made' or e.get('status') == 'done']
    L = ['# 26.x Change Control log', '',
         '_Written by the **! 26.x - Change Control** lab. Do not edit by hand: it is rebuilt on every save._', '',
         '## Open requests', '',
         '| Requested | Track | Change wanted | Why | Priority | By |', '|---|---|---|---|---|---|']
    L += ['| %s | %s | %s | %s | %s | %s |' % (cell(e['created']), cell(e['track']), cell(e['title']),
                                               cell(e.get('details')), cell(e.get('priority')), cell(e['name']))
          for e in sorted([r for r in reqs if r.get('status') != 'done'],
                          key=lambda r: ({'High': 0, 'Medium': 1, 'Low': 2}.get(r.get('priority'), 1), r['created']))] or ['| | | _none_ | | | |']
    L += ['', '## Changes made']
    month = None
    for e in sorted(made, key=lambda x: (x.get('done') or {}).get('at', x.get('created', '')), reverse=True):
        d = e.get('done') or {}
        m = d.get('at', e['created'])[:7]
        if m != month:
            month = m
            L += ['', '### ' + time.strftime('%B %Y', time.strptime(m, '%Y-%m')), '',
                  '| Done | Track | Change | What was done | By | Requested |', '|---|---|---|---|---|---|']
        req = '%s by %s' % (e['created'], e['name']) if e['type'] == 'request' else '-'
        L.append('| %s | %s | %s | %s | %s | %s |' % (cell(d.get('at', e['created'])), cell(e['track']), cell(e['title']),
                                                     cell(d.get('what', e.get('details'))), cell(d.get('name', e['name'])), cell(req)))
    if not made:
        L += ['', '_None yet._']
    return '\n'.join(L) + '\n'


def sync():
    """Push pending entries (if any) and refresh from GitHub. Returns True if in step.
    If someone else pushed first, our push is rejected: fetch again and retry
    (up to 4 tries, short random pause) before leaving the entries pending."""
    with lock:
        for attempt in range(4):
            if _sync_once():
                return True
            if not load_pending():
                return False           # a fetch problem, not a push race
            time.sleep(0.5 + secrets.randbelow(1500) / 1000)
        return False


def _sync_once():
        try:
            git('fetch', '-q', 'origin', BRANCH)
            git('reset', '-q', '--hard', 'origin/' + BRANCH)
            pend = load_pending()
            if pend:
                os.makedirs(os.path.join(REPO, 'changes'), exist_ok=True)
                for e in pend.values():
                    with open(os.path.join(REPO, 'changes', e['id'] + '.json'), 'w') as f:
                        json.dump(e, f, indent=2, sort_keys=True)
                with open(os.path.join(REPO, 'CHANGELOG.md'), 'w') as f:
                    f.write(changelog(sorted(repo_entries().values(), key=lambda x: x['created'], reverse=True)))
                git('add', '-A')
                if git('status', '--porcelain').strip():
                    first = list(pend.values())[0]
                    msg = '%s: %s (%s)' % ('Done' if first.get('status') == 'done' else 'Request' if first['type'] == 'request' else 'Made',
                                           first['title'][:60], (first.get('done') or {}).get('name') or first['name'])
                    if len(pend) > 1:
                        msg += ' +%d more' % (len(pend) - 1)
                    git('commit', '-q', '-m', msg)
                    git('push', '-q', 'origin', 'HEAD:' + BRANCH)
                save_pending({})
            state['last_ok'] = now()
            state['error'] = ''
            state['last_fetch'] = time.time()
            return True
        except Exception as ex:        # keep the entry, show the error, retry later
            state['error'] = str(ex)[:300]
            return False


def background():
    while True:
        time.sleep(30)
        sync()


def new_id():
    return time.strftime('%Y%m%d-%H%M%S', time.gmtime()) + '-' + secrets.token_hex(2)


def clean(v, n=4000):
    return str(v or '').strip()[:n]


def add_entry(d):
    kind = 'made' if d.get('type') == 'made' else 'request'
    e = {'id': new_id(), 'type': kind, 'created': now(), 'name': clean(d.get('name'), 80),
         'track': clean(d.get('track'), 120), 'title': clean(d.get('title'), 200), 'details': clean(d.get('details')),
         'priority': clean(d.get('priority'), 10) if kind == 'request' else '',
         'status': 'done' if kind == 'made' else 'open', 'done': None}
    if kind == 'made':
        e['done'] = {'at': e['created'], 'name': e['name'], 'what': e['details']}
    if not (e['name'] and e['track'] and e['title']):
        raise ValueError('Name, track and a short description are needed')
    p = load_pending(); p[e['id']] = e; save_pending(p)
    return e


def mark_done(eid, d):
    cur = {x['id']: x for x in all_entries()}.get(eid)
    if not cur:                        # made on another lab since our last fetch
        sync()
        cur = {x['id']: x for x in all_entries()}.get(eid)
    if not cur:
        raise ValueError('No such request (it may have been changed by someone else - reload the page)')
    if not (clean(d.get('name')) and clean(d.get('what'))):
        raise ValueError('Your name and what was done are needed')
    cur = dict(cur, status='done', done={'at': now(), 'name': clean(d.get('name'), 80), 'what': clean(d.get('what'))})
    p = load_pending(); p[eid] = cur; save_pending(p)
    return cur


def status():
    return {'pending': len(load_pending()), 'last_ok': state['last_ok'], 'error': state['error']}


PAGE = r'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>26.x Change Control</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;font:15px/1.45 -apple-system,Segoe UI,Roboto,Arial,sans-serif;background:#f4f6f9;color:#1d2433}
header{background:#141720;color:#fff;padding:14px 24px;display:flex;align-items:center;gap:16px;flex-wrap:wrap}
header h1{font-size:20px;margin:0}.sub{color:#b8c0cc;font-size:13px}.sp{flex:1}
#sync{font-size:13px;padding:5px 10px;border-radius:6px;background:#2a3142}#sync.ok{background:#1f6f43}#sync.warn{background:#9a6400}#sync.bad{background:#a12a2a}
nav.tabs{display:flex;gap:4px;padding:14px 24px 0}nav.tabs button{border:1px solid #cfd6e0;border-bottom:none;background:#e9edf3;padding:9px 16px;border-radius:8px 8px 0 0;font-size:14px;cursor:pointer}
nav.tabs button.on{background:#fff;font-weight:600}
main{background:#fff;margin:0 24px 24px;border:1px solid #cfd6e0;border-radius:0 8px 8px 8px;padding:20px 24px}
label{display:block;font-weight:600;margin:12px 0 4px}input,select,textarea{width:100%;font:inherit;padding:8px 10px;border:1px solid #c3cbd6;border-radius:6px}
textarea{min-height:110px;resize:vertical}.row{display:flex;gap:16px}.row>div{flex:1}
button.primary{background:#2457d6;color:#fff;border:none;padding:9px 18px;border-radius:6px;font-size:14px;cursor:pointer;margin-top:14px}
button.primary:disabled{opacity:.6}.msg{margin-top:10px;font-size:14px}.msg.err{color:#a12a2a}.msg.ok{color:#1f6f43}
.filters{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:14px}.filters button{border:1px solid #c3cbd6;background:#fff;padding:6px 12px;border-radius:16px;cursor:pointer}
.filters button.on{background:#1d2433;color:#fff;border-color:#1d2433}.filters input{width:260px}
.card{border:1px solid #dde3ea;border-radius:8px;padding:12px 14px;margin-bottom:10px}.top{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.title{font-weight:600}.meta{color:#5b6576;font-size:13px}.badge{font-size:12px;padding:2px 8px;border-radius:10px;border:1px solid}
.b-open{background:#fff4d6;border-color:#f0d58c}.b-done{background:#e3f6ea;border-color:#9fd9b3}.b-High{background:#fde8e8;border-color:#f3b2ad;font-weight:600}.b-Medium{background:#fff4d6;border-color:#f0d58c}.b-Low{background:#eef1f5;border-color:#cfd6e0}
.details{white-space:pre-wrap;margin-top:6px}.done{margin-top:8px;padding:8px 10px;background:#f2f8f4;border-radius:6px;white-space:pre-wrap}
.empty{color:#5b6576;padding:20px 0}
.month{margin-bottom:8px}.month>summary{cursor:pointer;font-weight:600;font-size:15px;padding:8px 0;border-bottom:2px solid #dde3ea;margin-bottom:10px}
.sep{font-size:15px;margin:14px 0 10px;padding-bottom:6px;border-bottom:2px solid #dde3ea}
</style></head><body>
<header><h1>26.x Change Control</h1><span class="sub">changes requested and changes made &middot; saved to GitHub</span><span class="sp"></span><span id="sync">Checking...</span></header>
<nav class="tabs"><button data-v="log" class="on">Log</button><button data-v="request">Request a change</button><button data-v="made">Record a change made</button></nav>
<main id="main"></main>
<datalist id="tracks"></datalist>
<script>
let data={entries:[],tracks:[],status:{}},view='log',filt='open',q='';
const $=s=>document.querySelector(s);
function el(t,a,...k){const e=document.createElement(t);for(const x in a||{}){if(x==='class')e.className=a[x];else if(x.startsWith('on'))e[x]=a[x];else e.setAttribute(x,a[x]);}for(const c of k)if(c!=null)e.append(c);return e;}
const me=()=>localStorage.getItem('cc-name')||'';
async function load(auto){data=await (await fetch('api/entries')).json();const dl=$('#tracks');dl.replaceChildren(...data.tracks.map(t=>el('option',{value:t})));drawSync();
 // the 30-second refresh only redraws the list, and never while someone is writing a Mark as done note
 if(view==='log'){if(!$('#list'))draw();else if(!auto||!document.querySelector('#list .editing'))drawList();}}
function drawSync(){const s=data.status,b=$('#sync');
 if(s.pending){b.className='warn';b.textContent='Not synced yet: '+s.pending+' entr'+(s.pending>1?'ies':'y')+' waiting - retrying every 30 s'+(s.error?' ('+s.error+')':'');}
 else if(s.error){b.className='bad';b.textContent='GitHub not reachable: '+s.error;}
 else{b.className='ok';b.textContent='Saved to GitHub ✓ '+(s.last_ok||'');}}
function setView(v){view=v;document.querySelectorAll('nav.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));draw();}
document.querySelectorAll('nav.tabs button').forEach(b=>b.onclick=()=>setView(b.dataset.v));
async function post(url,body){const r=await fetch(url,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});const j=await r.json();if(!r.ok)throw new Error(j.error||('HTTP '+r.status));return j;}
function nameField(){const i=el('input',{id:'name',placeholder:'e.g. Nathan'});i.value=me();i.oninput=()=>localStorage.setItem('cc-name',i.value.trim());return [el('label',{for:'name'},'Your name'),i];}
function form(kind){const M=$('#main');M.replaceChildren();
 const track=el('input',{id:'track',list:'tracks',placeholder:'Pick a track or type one'});
 const title=el('input',{id:'title',placeholder:kind==='request'?'Short summary of the change you want':'Short summary of the change you made'});
 const det=el('textarea',{id:'det',placeholder:kind==='request'?'What exactly, where (part / step / file), and why':'What you changed, where, and the commit or version if you have it'});
 const pri=el('select',{id:'pri'},...['High','Medium','Low'].map(p=>el('option',p==='Medium'?{selected:''}:{},p)));
 const msg=el('div',{class:'msg'});
 const btn=el('button',{class:'primary',onclick:async()=>{btn.disabled=true;msg.className='msg';msg.textContent='Saving to GitHub...';
   try{const name=$('#name').value.trim();localStorage.setItem('cc-name',name);
     const r=await post('api/entries',{type:kind,name,track:track.value,title:title.value,details:det.value,priority:pri.value});
     data.status=r.status;drawSync();msg.className='msg '+(r.status.pending?'err':'ok');
     msg.textContent=r.status.pending?'Kept, but not on GitHub yet - it will retry. Leave the lab open until the top bar turns green.':'Saved to GitHub ✓';
     title.value='';det.value='';await load();}
   catch(e){msg.className='msg err';msg.textContent=e.message;}btn.disabled=false;}},kind==='request'?'Save request':'Save change made');
 M.append(el('h2',{},kind==='request'?'Request a change':'Record a change made'),
  kind==='made'?el('p',{class:'meta'},'Finishing an existing request? Use Mark as done on it in the Log instead, so the two are linked.'):'',
  el('div',{class:'row'},el('div',{},...nameField()),el('div',{},el('label',{for:'track'},'Track'),track)),
  el('label',{for:'title'},'Change'),title,el('label',{for:'det'},kind==='request'?'Details and reason':'What was done'),det,
  kind==='request'?el('div',{},el('label',{for:'pri'},'Priority'),pri):'',btn,msg);}
function card(e){const d=e.done;const c=el('div',{class:'card'},
  el('div',{class:'top'},el('span',{class:'title'},e.title),el('span',{class:'badge '+(e.status==='done'?'b-done':'b-open')},e.type==='made'?'Made':e.status==='done'?'Done':'Open request'),
   e.type==='request'&&e.status!=='done'&&e.priority?el('span',{class:'badge b-'+e.priority},e.priority+' priority'):null),
  el('div',{class:'meta'},e.track+' · '+(e.type==='request'?'requested by ':'made by ')+e.name+' · '+e.created),
  e.details&&!(e.type==='made')?el('div',{class:'details'},e.details):null,
  d?el('div',{class:'done'},(e.type==='request'?'Done '+d.at+' by '+d.name+':\n':'')+d.what):null);
 if(e.type==='request'&&e.status!=='done'){const box=el('div',{style:'display:none'});const what=el('textarea',{placeholder:'What was changed, where, and the commit or version if you have it'});
  const nm=el('input',{placeholder:'Your name'});nm.value=me();const msg=el('div',{class:'msg'});
  const save=el('button',{class:'primary',onclick:async()=>{save.disabled=true;msg.className='msg';msg.textContent='Saving to GitHub...';
    try{localStorage.setItem('cc-name',nm.value.trim());const r=await post('api/done/'+e.id,{name:nm.value,what:what.value});data.status=r.status;await load();}
    catch(err){msg.className='msg err';msg.textContent=err.message;save.disabled=false;}}},'Save as done');
  box.append(el('label',{},'Your name'),nm,el('label',{},'What was done'),what,save,msg);
  c.append(el('button',{class:'primary',onclick:ev=>{ev.target.style.display='none';box.style.display='block';box.classList.add('editing');}},'Mark as done'),box);}
 return c;}
function draw(){if(view!=='log')return form(view);const M=$('#main');M.replaceChildren();
 const fb=(k,t)=>el('button',{class:filt===k?'on':'',onclick:()=>{filt=k;draw();}},t);
 const s=el('input',{placeholder:'Filter by track or text',value:q});s.oninput=()=>{q=s.value;drawList();};
 M.append(el('div',{class:'filters'},fb('open','Open requests'),fb('made','Changes made'),fb('all','All'),s),el('div',{id:'list'}));drawList();}
function drawList(){const L=$('#list');if(!L)return;const ql=q.toLowerCase();
 const xs=data.entries.filter(e=>filt==='all'||(filt==='open'?(e.type==='request'&&e.status!=='done'):(e.status==='done')))
  .filter(e=>!ql||(e.track+' '+e.title+' '+e.details+' '+e.name+' '+((e.done||{}).what||'')).toLowerCase().includes(ql));
 if(!xs.length){L.replaceChildren(el('div',{class:'empty'},filt==='open'?'No open requests.':'Nothing here yet.'));return;}
 const groups=[];const add=(k,label,e)=>{let g=groups.find(g=>g.k===k);if(!g){g={k,label,xs:[]};groups.push(g);}g.xs.push(e);};
 if(filt==='open'){const rank={High:0,Medium:1,Low:2};
  xs.sort((a,b)=>((rank[a.priority]??1)-(rank[b.priority]??1))||(b.created>a.created?1:-1));
  xs.forEach(e=>{const p=rank[e.priority]!==undefined?e.priority:'Medium';add(p,p+' priority',e);});
  L.replaceChildren(...groups.map(g=>el('div',{},el('h3',{class:'sep'},g.label+' ('+g.xs.length+')'),...g.xs.map(card))));return;}
 // newest first, one collapsible section per month; the newest two months start open
 const when=e=>(e.status==='done'&&e.done&&e.done.at)||e.created;
 xs.sort((a,b)=>when(b)>when(a)?1:-1);
 const MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
 xs.forEach(e=>{const w=when(e);add(w.slice(0,7),MON[+w.slice(5,7)-1]+' '+w.slice(0,4),e);});
 L.replaceChildren(...groups.map((g,i)=>{const d=el('details',{class:'month'},el('summary',{},g.label+' ('+g.xs.length+')'),...g.xs.map(card));
  d.open=ql?true:(g.k in monthOpen?monthOpen[g.k]:i<2);d.ontoggle=()=>{if(!ql)monthOpen[g.k]=d.open;};return d;}));}
const monthOpen={};
load();setInterval(()=>load(true),30000);
</script></body></html>'''


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype='application/json'):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header('Content-Type', ctype + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        path = self.path.split('?')[0].rstrip('/')
        if path in ('', '/index.html'):
            return self.send(200, PAGE, 'text/html')
        if path.endswith('/api/entries') or path == '/api/entries':
            if time.time() - state['last_fetch'] > 10:
                sync()
            return self.send(200, json.dumps({'entries': all_entries(), 'tracks': TRACKS, 'status': status()}))
        return self.send(404, '{"error":"not found"}')

    def do_POST(self):
        path = self.path.split('?')[0].rstrip('/')
        try:
            n = int(self.headers.get('Content-Length') or 0)
            d = json.loads(self.rfile.read(min(n, 100000)) or b'{}')
            m = re.search(r'/api/done/([0-9a-f-]+)$', path)
            if path.endswith('/api/entries'):
                e = add_entry(d)
            elif m:
                e = mark_done(m.group(1), d)
            else:
                return self.send(404, '{"error":"not found"}')
        except ValueError as ex:
            return self.send(400, json.dumps({'error': str(ex)}))
        sync()
        return self.send(200, json.dumps({'entry': e, 'status': status()}))


if __name__ == '__main__':
    sync()
    threading.Thread(target=background, daemon=True).start()
    ThreadingHTTPServer(('0.0.0.0', PORT), H).serve_forever()
