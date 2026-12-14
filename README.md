# Exit Rehearsal
[Live demo](https://exit-rehearsal-sol.alisoncatster.chatgpt.site)

Use Python 3.12. Run python fetch.py followed by python build.py and open index.html. Public endpoints may rate-limit calls. Fresh results vary. For optional tests install Playwright for Python and its Chromium browser, then run python test.py. Screenshots below reflect the original run.
## How CoinGecko API is used
https://api.coingecko.com/api/v3/coins/solana/market_chart?vs_currency=usd&days=30 supplied history. The worst exact 24h SOL return drives all scenarios. This is a historical shock, not a predicted quantile.
## How Solana is used
https://api.geckoterminal.com/api/v2/networks/solana/pools?page=1 supplied geckoterminal. Filter by wrapped SOL quote mint and positive reserve. Pools are a convenience sample, not market-wide coverage. Current pool reserves are shocked hypothetically, not reconstructed historically. See in-app model limitations.
![Baseline](0.png)
![Reduced liquidity](1.png)
![Large exit](2.png)
![Assumptions](3.png)

## Independent check
After fetching, run python audit.py with Node 22+ on PATH. It runs the generated JavaScript against a simulated table and checks 16 scenarios per pool using decimal reserve accounting. Browser checks write check-*.png so the reference images stay intact. Pool count and prices change with each fetch. The original demo used 19 pools.

The refreshed sample used for local validation had 18 pools (288 simulated exits), compared with 19 in the original demo. Built with AI assistance.
