Testnet host check for team **technocore-pulse** (keyless observer, prep-kit procedure; no keys, wallet, stake or signing).

**Host:** dedicated Linux VM, Ubuntu 24.04 amd64, 4 vCPU AMD EPYC, 8 GB RAM, NVMe, 1 Gbps, public IPv4 `167.86.119.189`, Docker Engine 29. Inbound TCP 30333 open; node RPC on loopback only. (Qualification host for the seat itself is the dedicated server named in the application; this host is the rehearsal and standby RPC replica.)

**Pinned inputs**
- image: `ghcr.io/flop-labs/flop-core/node-testnet:v0.1.486@sha256:811c84ccc5c49a5608da8d5aaef16f6b076b70b9b7bc26f7a292445c391711ea`
- raw spec SHA-256: `485ecb44635609ab261ea3002c3c9fdc7a5dab38caf28a86f654cadf443893be` (verified with `sha256sum -c`)
- flags: `--state-pruning archive --blocks-pruning archive --rpc-methods safe --no-telemetry --no-mdns`, `--public-addr /ip4/167.86.119.189/tcp/30333`

**Receipt 1 — synced from genesis over public P2P (started 2026-12-01 12:30 UTC)**
```
UTC=2026-12-01T19:30:53Z
local_genesis=0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800
public_genesis=0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800 genesis_ok=yes
local_finalized=543903 public_finalized=543904 common_height=543903
local_hash=0xfefd6c566daa79de8daf2bb5be0fb230a77da50c419c226844043174be65a071
public_hash=0xfefd6c566daa79de8daf2bb5be0fb230a77da50c419c226844043174be65a071 hash_ok=yes
peer_id=12D3KooWKmN49kiiJFZXS9Vwow14oXabykPv499EzHSR81dLcNnf
health={"peers":21,"isSyncing":false,"shouldHavePeers":true}
```

**Receipt 2 — after a container restart on the same data volume (2026-12-01 23:25 UTC)**
```
UTC=2026-12-01T23:29:56Z
local_genesis=0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800
public_genesis=0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800 genesis_ok=yes
local_finalized=555975 public_finalized=555975 common_height=555975
local_hash=0x4f85369bf86f5f35136609c3eb2aba93ac53ad3d50e9dd17f15d30c3a3b8c85d
public_hash=0x4f85369bf86f5f35136609c3eb2aba93ac53ad3d50e9dd17f15d30c3a3b8c85d hash_ok=yes
peer_id=12D3KooWKmN49kiiJFZXS9Vwow14oXabykPv499EzHSR81dLcNnf
health={"peers":9,"isSyncing":false,"shouldHavePeers":true}
```

Same peer ID before and after the restart; finalized height and common-height hash advanced and match the public RPC (`https://testnet.flop.network`). Public multiaddress: `/ip4/167.86.119.189/tcp/30333/p2p/12D3KooWKmN49kiiJFZXS9Vwow14oXabykPv499EzHSR81dLcNnf`. The node stays up as a keyless replica; happy to share the per-host worksheet privately.
