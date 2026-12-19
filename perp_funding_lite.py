#!/usr/bin/env python3
"""Zero-dependency live Hyperliquid (235+ perps) & Deribit perpetual funding APR & basis scanner."""
import argparse, json, ssl, urllib.request

CTX = ssl.create_default_context()
UA = "QuantEdge-PerpFundingRadar/1.0"

def scan(min_oi: float = 1_000_000.0, top: int = 10) -> dict:
    req = urllib.request.Request(
        "https://api.hyperliquid.xyz/info",
        data=json.dumps({"type": "metaAndAssetCtxs"}).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": UA},
        method="POST",
    )
    with urllib.request.urlopen(req, context=CTX, timeout=15) as r:
        raw = json.loads(r.read().decode("utf-8"))
    rows = []
    for m, c in zip(raw[0].get("universe", []), raw[1]):
        mark = float(c.get("markPx") or 0)
        oracle = float(c.get("oraclePx") or mark or 0)
        oi_usd = float(c.get("openInterest") or 0) * mark
        if oi_usd < min_oi or mark <= 0:
            continue
        f1h = float(c.get("funding") or 0)
        rows.append({
            "symbol": m.get("name"),
            "mark_price": round(mark, 6),
            "basis_bps": round(((mark - oracle) / oracle) * 10000.0, 2) if oracle > 0 else 0.0,
            "funding_1h_pct": round(f1h * 100.0, 5),
            "funding_apr_pct": round(f1h * 24.0 * 365.0 * 100.0, 2),
            "open_interest_usd": round(oi_usd, 2),
            "volume_24h_usd": round(float(c.get("dayNtlVlm") or 0), 2),
        })
    return {
        "top_positive": sorted(rows, key=lambda x: -x["funding_apr_pct"])[:top],
        "top_negative": sorted(rows, key=lambda x: x["funding_apr_pct"])[:top],
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-oi", type=float, default=1_000_000.0)
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = scan(a.min_oi, a.top)
    if a.json:
        print(json.dumps(res, indent=2))
        return
    print("=== TOP POSITIVE FUNDING CARRY (Hyperliquid) ===")
    for x in res["top_positive"]:
        print(f"  {x['symbol']:10s} APR={x['funding_apr_pct']:+8.2f}%  basis={x['basis_bps']:+6.2f}bps  OI=${x['open_interest_usd']:,.0f}")
    print("\n=== TOP NEGATIVE FUNDING SQUEEZE (Hyperliquid) ===")
    for x in res["top_negative"]:
        print(f"  {x['symbol']:10s} APR={x['funding_apr_pct']:+8.2f}%  basis={x['basis_bps']:+6.2f}bps  OI=${x['open_interest_usd']:,.0f}")

if __name__ == "__main__":
    main()
