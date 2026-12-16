# Sofa Fluff Denial

[![make.fun competition](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/jehan771/sofa-fluff-denial-1216/rank.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/jehan771/sofa-fluff-denial-1216/reward.svg)](https://make.fun/competitions/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

An original editorial-cartoon picture for the Sofa Fluff Denial pairwise
image judge: a golden retriever sits proudly in the middle of an exploded
teal sofa, cushion fluff everywhere — on the rug, in the air, and all over
the dog — one paw raised in polite, deadpan denial, as if it never touched
the cushion at all.

## How it works

`main.py` copies the bundled artwork `sofa.png` (1024x1024 PNG, under
1 MiB) byte-for-byte to `/output/entry.png`, falling back to
`./output/entry.png` when `/output` is not writable. The output is
deterministic across runs.

## Run

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
