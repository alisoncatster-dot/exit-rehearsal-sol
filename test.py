from build import *
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(chromium_sandbox=True)
 p=b.new_page(offline=True,viewport={'width':1280,'height':900})
 p.goto(Path('index.html').resolve().as_uri())
 for i,(z,f) in enumerate([(1000,100),(1000,20),(15000,20)]):
  p.evaluate(f"size.value={z};depth.value={f};draw()")
  values=p.locator('tbody tr').evaluate_all("a=>a.map(x=>Number(x.cells[3].textContent.slice(1)))")
  assert len(values)==len(pools)
  for a,(v,*_) in zip(values,sorted(pools)):assert abs(a-z*(1-loss(z,v,r,f/100)))<.0051
  p.screenshot(path=f'check-{i}.png')
 p.locator('body > details summary').click()
 p.screenshot(path='check-3.png')
 print('UI values passed')
