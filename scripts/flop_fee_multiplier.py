#!/usr/bin/env python3
"""flop_fee_multiplier — the chain's TransactionPayment.NextFeeMultiplier (1e18 = 1.0x), stdlib only.

Miners quote their gas-covering escrow minimum as a base amount times this multiplier (a miner answered
"14.17 FLOP … at 4.51x fee multiplier" when the chain read 4.5x), so a spend loop can wait for calm
blocks instead of locking escrow that will be refused.

  python3 scripts/flop_fee_multiplier.py --rpc http://127.0.0.1:9944
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flop_balance import twox128  # noqa: E402

KEY = "0x" + (twox128(b"TransactionPayment") + twox128(b"NextFeeMultiplier")).hex()


def read(rpc_url: str) -> float | None:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "state_getStorage", "params": [KEY]}).encode()
    req = urllib.request.Request(rpc_url, data=body, headers={"Content-Type": "application/json", "User-Agent": "technocore-pulse/fee-multiplier"})
    with urllib.request.urlopen(req, timeout=20) as r:
        raw = json.load(r).get("result")
    if not raw:
        return None
    return int.from_bytes(bytes.fromhex(raw[2:]), "little") / 1e18


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rpc", default="https://testnet.flop.network")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    m = read(a.rpc)
    print(json.dumps({"fee_multiplier": m}) if a.json else f"fee multiplier: {m:.3f}x" if m is not None else "fee multiplier: unavailable")
    return 0 if m is not None else 1


if __name__ == "__main__":
    raise SystemExit(main())
