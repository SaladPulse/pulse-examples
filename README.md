# pulse-examples

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE) [![Release](https://img.shields.io/github/v/release/SaladPulse/pulse-examples?include_prereleases)](https://github.com/SaladPulse/pulse-examples/releases) [![Check](https://github.com/SaladPulse/pulse-examples/actions/workflows/check.yml/badge.svg)](https://github.com/SaladPulse/pulse-examples/actions/workflows/check.yml) [![Stars](https://img.shields.io/github/stars/SaladPulse/pulse-examples?style=flat)](https://github.com/SaladPulse/pulse-examples/stargazers) [![Last commit](https://img.shields.io/github/last-commit/SaladPulse/pulse-examples)](https://github.com/SaladPulse/pulse-examples/commits) ![Made by SAL'AD PULSE](https://img.shields.io/badge/made%20by-SAL'AD%20PULSE-ff3b2a) 

Runnable examples for the SAL'AD PULSE open data: download an index, rank assets by discussion, compare L1 networks, export CSV.

## Why

Short scripts (under 40 lines each) that you can read in a minute and adapt. Python 3.9+ and `requests`.

## Quick start

```bash
pip install requests
python3 scripts/01_overview.py
python3 scripts/02_coin_card.py bitcoin
python3 scripts/03_index_history_csv.py discussion bitcoin > discussion_btc.csv
python3 scripts/04_l1_networks.py 24
```

## Scripts

| File | What it does | Endpoint |
|---|---|---|
| `01_overview.py` | Social Index, fear and greed, trending | `/api/v1/overview` |
| `02_coin_card.py` | asset card, a few indices | `/api/v1/coins/{id}` |
| `03_index_history_csv.py` | index history to CSV | `/api/v1/index/{key}` |
| `04_l1_networks.py` | L1 networks ranked by mentions | `/api/v1/l1/networks` |


Open endpoints: 120 requests per minute. Attribution: `SAL'AD PULSE, altpulse.pro`.

> Not financial advice. Data is informational.
