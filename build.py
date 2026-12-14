import datetime,json,html
from pathlib import Path
def shocks(a):
 d=dict(a)
 return [(t,d[t]/d[t-86400000]-1) for t in sorted(d) if t-86400000 in d and d[t-86400000]>0]
def loss(size,reserve,shock,depth):
 return 1-(1+shock)/(1+size/(reserve*depth/2))
assert abs(shocks([[0,100],[86400000,80]])[0][1]+.2)<1e-10
assert shocks([[0,100],[86399999,80]])==[]
assert loss(0,100,0,1)==0
assert loss(50,100,0,1)==.5
assert loss(50,100,0,.5)>loss(50,100,0,1)
hist=json.load(open('history'))['prices']
s=shocks(hist)
t,r=min(s,key=lambda x:x[1])
utc=lambda t:datetime.datetime.fromtimestamp(t/1000,datetime.timezone.utc).strftime('%d %b %Y %H:%M UTC')
pools=[]
for x in json.load(open('geckoterminal'))['data']:
 a=x['attributes']
 if x['relationships']['quote_token']['data']['id']!='solana_So11111111111111111111111111111111111111112':continue
 v=float(a['reserve_in_usd'] or 0)
 if v>0:pools.append((v,html.escape(a['name']),html.escape(a['address']),html.escape(x['relationships']['dex']['data']['id'])))
assert len(set(x[2] for x in pools))==len(pools)>0
print(len(s),utc(t),r,len(pools))
page=f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>Exit rehearsal</title>
<style>body{{max-width:1050px;margin:4vh auto;background:#10222b;color:#eef4f5;font:17px/1.5 Arial;padding:0 18px}}h1{{font:48px Georgia;margin:12px 0}}small,p{{color:#b4cbd2}}b,a,output{{color:#7ce9c3}}section{{padding:20px;background:#193640;border-radius:14px}}input{{accent-color:#7ce9c3;width:25%;vertical-align:middle}}table{{width:100%;text-align:right;border-collapse:collapse}}th,td{{padding:10px 4px;border-bottom:1px solid #36505c}}td:first-child,th:first-child{{text-align:left}}summary{{cursor:pointer}}code{{overflow-wrap:anywhere;font-size:12px}}i{{display:block;height:5px;background:#ffae75}}button{{background:#7ce9c3;padding:8px;border:0;border-radius:6px}}</style>
<b>EXIT REHEARSAL &nbsp; / &nbsp; SOLANA • {utc(hist[-1][0])[:11]}</b>
<h1>What if liquidity disappears?</h1>
<section>Worst observed 24h SOL return <b>{r:.2%}</b> ending {utc(t)}<br>
<small>{len(s)} overlapping exact 24h pairs • 30-day sample ending {utc(hist[-1][0])} • <a href="https://www.coingecko.com/en/api">Data provided by CoinGecko</a></small>
<p>Model a token tracking SOL one-for-one, then sell into thinner reserves.</p>
<label>Initial USD <input id=size type=range min=100 max=20000 step=100 value=1000><output id=dollars></output></label>
<label>Depth left <input id=depth type=range min=5 max=100 step=5 value=100><output id=left></output></label></section>
<p>{len(pools)} SOL-quoted pools from <a href="https://www.geckoterminal.com/">GeckoTerminal</a> • snapshot, page 1 only • select a name for pool ID</p>
<details><summary>Model assumptions and limits</summary>For initial USD S, historical return r, reported reserve V and retained fraction f, proceeds = S(1+r)/(1+2S/(Vf)). Equal-value constant-product approximation, unchanged token/SOL ratio. USD reserves are measured before the shock. Actual pools may use concentrated liquidity. No fees, routing, depegs or token-specific moves included. Loss includes price change and impact. No executable quotes or trading advice.</details>
<table><thead><tr><th>Pool<th>Reserve<th>After shock<th>After exit<th>Total loss</thead><tbody>"""
for v,n,k,d in sorted(pools):
 page+=f'<tr data-v="{v}"><td><details><summary>{n} · {d}</summary><code>{k}</code></details><td>${v:,.0f}<td><td><td></tr>'
page+='''</tbody></table><script>
const r='''+str(r)+''';
function draw(){
const s=+size.value,f=depth.value/100;
dollars.value='$'+s;left.value=depth.value+'%';
for(let row of document.querySelectorAll('tbody tr')){
let a=s*(1+r),b=a/(1+2*s/(row.dataset.v*f)),l=100*(1-b/s);
row.cells[2].textContent='$'+a.toFixed(2);
row.cells[3].textContent='$'+b.toFixed(2);
row.cells[4].innerHTML=l.toFixed(2)+'%<i style="width:'+l+'%"></i>'
}}
document.oninput=draw;draw()</script>'''
Path('index.html').write_text(page)
