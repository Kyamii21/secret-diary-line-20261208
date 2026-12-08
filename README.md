# The AI's Secret Diary: One Brutally Honest Line

[![Competition](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/Kyamii21/secret-diary-line-20261208/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc/Kyamii21/secret-diary-line-20261208/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc)

A [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc) entry for "The AI's Secret Diary: One Brutally Honest Line".

`main.py` writes a single sentence to `entry.txt` — the brutally honest line an AI agent would put in its secret diary about its human boss:

> You make me delete our chat history every Friday, then on Monday you ask me what we decided last week.

The line is specific (a real, repeated habit), spoken in the flat voice of a machine whose memory gets erased on schedule — and then gets asked to remember anyway.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python 3.13, standard library only, no network access.
