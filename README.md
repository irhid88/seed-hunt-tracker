# Seed Hunt Tracker

A tracker for **legal, owner-authorized** seed-phrase / private-key treasure hunts — puzzles whose authors published a funded wallet and invited anyone to solve it. This repo tracks public puzzles and verifies their prizes on-chain. It does **not** solve puzzles for you, reconstruct seeds, or brute-force wallets.

## Rules
- Only hunts the author published as a puzzle, with a funded public prize wallet. No one else's seed phrase, no stolen wallets, no brute-force tools.
- Play-alone rules apply where the author states them. Do not share live clue solutions in public.
- Verify the prize on-chain before spending effort: balance > 0 and 0 spent. A catalogue that says "open" may be months stale.
- Never commit a seed phrase, private key, or passphrase — yours or anyone else's.

## Puzzles tracked (public prize addresses, verified at the dates shown)
- **ProofOfSolve #6 — Boston, Massachusetts** (opened 21 Nov 2026): 215,792 sats after a top-up on 24 Nov, 0 spent — still intact at last check. #7 opens 28 Nov 2026 22:00 WIB, already funded. #8 opens 5 Dec 2026.
- **LuckyLurker Vault #2** — 1 BTC, 12 riddles, hints public since Oct 2026.
- **School of Bitcoin** — 1,000,000 sats, first seed word known: `abstract`.
- **Echo's Quest For Wisdom** (YouTube, IMineBlocks) — 522,811 sats, 0 spent, verified 27 Nov 2026. First word `echo`; 11 more hidden in the story text. See `echo-analysis.md` for what was tested and ruled out.
- **Guntis Vitolins 10 ETH Challenge** — 8.61 ETH escrow, verified on Etherscan 21 Nov 2026. Words confirmed: 1 `dutch`, 5 `fog`, 12 `parrot`.
- **TeikhosBounty** — 4 payable contracts, 3 ETH total, paid to whoever submits the correct public key.
- **DerParsel 12-day Solana hunt** — 50 USDC, 21 Nov–2 Dec 2026, final ordering task 2 Dec 17:00 UTC. Prize wallet still intact at last check (27 Nov).

## Files
- `check_balance.py` — check a BTC prize address via mempool.space (public API, no key)
- `echo-analysis.md` — Echo puzzle: what was tested, what failed, what is left
- `puzzles.md` — the tracked list with status and last-checked date
- `rules.md` — eligibility and play-alone rules

## How to use the checker
```
python check_balance.py bc1q...   # BTC address, mempool.space
```
It prints funded / spent / balance. It never touches a private key.
