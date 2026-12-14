import urllib.request,json
from pathlib import Path
files={}
for name,url,key in [('history','https://api.coingecko.com/api/v3/coins/solana/market_chart?vs_currency=usd&days=30','prices'),('geckoterminal','https://api.geckoterminal.com/api/v2/networks/solana/pools?page=1','data')]:
 with urllib.request.urlopen(url,timeout=30) as response:
  raw=response.read()
  if not json.loads(raw).get(key):raise ValueError('Missing '+key)
  files[name]=raw
for name,raw in files.items():Path(name).write_bytes(raw)
