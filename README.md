# Crypto Perp Funding Rate & Basis Arbitrage Radar

> **Live Real-Time Funding Arbitrage Terminal**: https://stylefuse.top/funding/ · [All 7 Commercial Kits](https://stylefuse.top/store/) · [Live x402 / MCP API](https://stylefuse.top/x402/health)

Zero-dependency Python 3 scanner ranking **235+ Hyperliquid perpetual futures** by annualized funding APR (`funding_1h * 24 * 365`), mark-vs-oracle basis (bps), and open interest (`>= $1M` liquidity filter) for delta-neutral cash-and-carry strategies.

## Quick Start (Zero `pip install`, Zero API Keys)
```bash
python3 perp_funding_lite.py --min-oi 1000000 --top 10
```

## Live Hosted Terminal & Pay-Per-Call x402 / MCP API
- **Free Live Web Terminal (Hyperliquid + Deribit)**: https://stylefuse.top/funding/
- **x402 API (`$0.002` Base USDC/call)**: `GET https://stylefuse.top/x402/v1/crypto/derivatives-funding-oi?symbols=BTC,ETH,SOL,HYPE`
- **Official MCP Registry**: `top.stylefuse/quantedge-labs` (`POST https://stylefuse.top/x402/mcp`)
- **Full Multi-Venue Commercial Kit ($29 PayPal or Base USDC)**: https://stylefuse.top/store/
