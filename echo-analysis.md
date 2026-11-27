# Echo — analysis (27 Nov 2026)
Video: "A Bitcoin Puzzle - Echo's Quest For Wisdom", IMineBlocks, https://www.youtube.com/watch?v=k5WIlZcXJHI (5:05).
Prize verified on-chain 27 Nov 2026: 522,811 sats, 0 spent — still intact.
Rules: first word `echo`, 11 more hidden in the story text.

What was tested (BIP39 checksum + address derivation, all failed):
- First / last / unique-first 11 words of the story; frequency; first/last word per paragraph; stride; 11-word windows; token positions.
- Capitalised words in the auto-captions: 8,736 combinations tested, 314 passed checksum by chance, 0 matched the prize address — hypothesis dead.
- Visual check, frame by frame: the video is 2 static images + 1 title card. No word is coloured, bold, highlighted, or shown alone. The title card shows the prize address + a QR code (not yet decoded).

What is left: decode the QR, audio emphasis not visible in captions, or another pattern in the story text. No seed words are published here.
