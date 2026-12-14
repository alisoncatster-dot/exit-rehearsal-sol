"""Cross-check generated display code with constant-product reserve conservation."""
from build import pools,page,r
from decimal import Decimal as D
import subprocess,json,re
vs=re.findall(r'<tr data-v="([^"]+)"',page)
assert len(vs)==len(pools)
cases=[[s,f] for s in [100,1000,15000,20000] for f in [5,20,50,100]]
js="""const size={},depth={},left={},dollars={};
const rows=VS.map(v=>({dataset:{v},cells:[{},{},{},{},{}]}))
const document={querySelectorAll:()=>rows}
""".replace('VS',json.dumps(vs))+page.split('<script>')[1].split('</script>')[0]+"""
for(const [s,d] of CASES){
 size.value=s; depth.value=d; draw()
 console.log(JSON.stringify(rows.map(x=>x.cells[3].textContent.slice(1))))
}
""".replace('CASES',json.dumps(cases))
lines=subprocess.check_output(['node','-'],input=js,text=True).splitlines()
assert len(lines)==len(cases)
for (s,f),line in zip(cases,lines):
 values=json.loads(line)
 assert len(values)==len(vs)
 for v,actual in zip(vs,values):
  x=D(v)*f/200
  out=(x-x*x/(x+s))*(1+D(str(r)))
  assert abs(out-D(actual))<=D('0.005001')
print('PASS',len(vs)*len(lines),'exit amounts, simulated DOM, Node + decimal reference')
