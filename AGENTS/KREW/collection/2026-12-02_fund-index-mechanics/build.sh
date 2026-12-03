#!/usr/bin/env bash
# KREW A4: re-fetch the fund-mechanics sources into a NEW dated folder (pass it as $1). Run from repo root.
# S&P's methodology PDF returned 403 to automated access on 2026-12-02: do not retry it by script; read it by hand or cite REGINALD's 10/12 record.
set -euo pipefail
OUT="${1:?usage: build.sh <new dated folder>}"; mkdir -p "$OUT/source"
curl -sS -L -o "$OUT/source/ssga_kre_fund_page.html" 'https://www.ssga.com/us/en/individual/etfs/state-street-spdr-sp-regional-banking-etf-kre'
curl -sS -L -o "$OUT/source/factsheet-us-en-kre.pdf" 'https://www.ssga.com/library-content/products/factsheets/etfs/us/factsheet-us-en-kre.pdf'
.venv/bin/python -I -c "import yfinance as yf; yf.Ticker('KRE').dividends.to_csv('$OUT/source/yahoo_kre_distributions.csv')"
# Prospectus: SEC EDGAR, SPDR Series Trust (CIK 1064642), latest 485BPOS; fetch with the declared SEC contact (scripts/sec_contact.py sec_ua()).
sha256sum "$OUT"/source/*
