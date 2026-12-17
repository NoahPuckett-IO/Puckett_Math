# Erdős #647: notes from a computer search

*Noah Puckett · November 2026 · working notes*

**In one sentence.** A sieve search for a single n > 24 that would settle Erdős #647 found no such n in the ranges covered.

Goal: find n > 24 with tau(n-k) <= k+2 for all 0<k<n (a single witness solves Erdős 647, £25 prize).
Method: search647.py (n = 720720 t; sieve 14 forced forms with primes <= 1e4; exact tau screen k <= 3000).
Validated: new sieve == old sieve on test blocks; tau lower bound never exceeds true tau (3000 random checks).

## Coverage ledger (contiguous unless noted)
| Machine | Script | Range start | Log dir | Status |
|---|---|---|---|---|
| PC | search.py (old) | n = 1e24 | erdos647/logs | DONE: n in [1e24, 1000000004792788000441440) |
| PC | search2.py, 12 workers | n = 1000000004792788000441440 | erdos647/logs2 | running |
| PC | search647.py, 4 workers | n = 1e26 | ~/math/Erdos647/logs_pc_1e26 | running |
| Mac | search.py (old), 6 workers | n = 1e25 | ~/erdos647/logs | DONE: blocks 0-347, n in [1e25, 10000000012540528000090080) |
| Mac | search647.py, 6 workers | n = 10000000012540528000090080 | ~/math/Erdos647/logs_mac | running, ~1.6e8 t/s total |

No CANDIDATE or deep lines anywhere so far.

## Status 2026-11-30 00:42Z
PC 16 workers ~5.5e7 t/s; Mac 6 workers ~1.6e8 t/s (Mac is ~8x faster per worker). SSH to Mac works (host key verified against the old one).
watch.sh polls both machines every 10 min -> watch.log, CANDIDATES.txt. No candidates.

## Restart 2026-11-30 ~00:55Z: faster sieve (SIEVE_P=300, SEG=512KB), ~4x per worker on PC
Old runs stopped; contiguous coverage before restart:
- PC search2 (logs2): [1000000004792788000441440, 1000000055135080000441440)
- PC 1e26 (logs_pc_1e26): [1e26, 100000000010342332000180080)
- Mac (logs_mac): [10000000012540528000090080, 10000000106234128000090080)
New runs (search647.py v2):
| Machine | Workers | Start n | Log dir |
|---|---|---|---|
| PC | 12 | 1000000055135080000441440 | logs_pc_A |
| PC | 4 | 100000000010342332000180080 | logs_pc_B |
| Mac | 6 | 10000000106234128000090080 | logs_mac2 |
