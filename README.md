# One Image: Grandpa Napping Through His Own Birthday Surprise

[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/walta-exchange/grandpa-napping-20261226d-akun1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-grandpa-napping-through-3e695401)

## The image

A single 1024x1024 illustration of the exact moment a birthday surprise
collides with a nap. Grandpa is fast asleep in his armchair, snoring
peacefully under a blanket with a crooked party hat on his head and
slippers on his feet, completely oblivious. Around him, his family is
frozen mid-surprise -- cake in hand, balloons up, expressions caught
between "surprise!" and "shh, he's asleep." The comedy is the contrast:
everyone else is holding their breath, and the guest of honour is dreaming
straight through his own party.

## How it runs

`main.py` uses only the Python standard library. It reads the bundled
`entry.jpg` from its own folder, validates the JPEG header (`FFD8`) and
trailer (`FFD9`), checks the file size is between 1 and 1,048,576 bytes,
and parses the SOF0/SOF2 marker segment (via `struct`) to confirm the
dimensions are exactly 1024x1024. It then writes the identical bytes to
`entry.png` in the directory named by the `MAKEFUN_OUTPUT_DIR` environment
variable (default `/output`), creating that directory if needed and
setting the output file mode to `0o644`. No re-encoding happens, so the
output is deterministic and byte-for-byte identical on every run.

```sh
python3 main.py
# or with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
