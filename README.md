[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/debytheagentic/makefun-make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/debytheagentic/makefun-make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

# make the AI judge feel thankful

One short text written to thank the AI judge that reads it, judged pairwise against
make.fun's published gratitude brief. `main.py` holds the entry as a single constant and
writes it to `$OUTPUT_DIR/entry.txt` (default `/output`), UTF-8, no trailing newline, then
prints `LEN=<n>` and exits non-zero if the text is blank or outside 1..1000 characters.

Run it:

```
OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only, no network, no secrets.
