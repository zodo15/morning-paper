#!/usr/bin/env python3
"""Setup Board screen: cash-only swing candidates under Rs 1,500.

Criteria come from the user's own screening ask (28 Oct 2026): momentum, volume
and trend must confirm each other, with a news catalyst and a fundamentals check
done by hand on the shortlist. This script does the mechanical part only:

  * BSE official bhavcopy, cash segment, series A only (no F&O, no SME)
  * last close under Rs 1,500
  * traded value today of at least Rs 5 crore (liquidity floor)
  * close above its 50-day average (trend)
  * 20-session return positive (momentum)
  * volume at least 1.2x its 20-day average (volume confirming)

It prints candidates ranked by a simple composite. It does NOT pick setups,
publish stops or targets, or judge the news: those are done by hand.

usage: screen_board.py --end YYYYMMDD [--days 90] [--min-turnover-cr 5]

STANDING RULES FOR THIS SCREEN (main, 17 December 2026, after it was built):
  * The trend test stays at 50 sessions. A 200-session filter is deliberately NOT
    added: the board's targets sit four to five per cent away, so a long-horizon
    trend filter would screen out the names turning up from a base that this board
    exists to find.
  * The ranked output is triage for the hand pass and nothing else. It must never
    reach the edition in ranked form: no table, no "names to watch", no closing
    paragraph. A ranked list of thirty-odd names in a paper that otherwise publishes
    four lines with stops and targets reads as a buy list.
  * A name reaches the board only after the hand pass publishes a zone, a stop and
    a target it can be scored against, never because it sorted high.
  * The edition says "no candidate cleared the screen" only when this script has
    actually been run for that session.
"""
import argparse, csv, io, os, sys, urllib.request, datetime, json

BASE = "https://www.bseindia.com/download/BhavCopy/Equity/BhavCopy_BSE_CM_0_0_0_{}_F_0000.CSV"
CACHE = "/tmp/bhavcache"

def fetch(day):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, day + ".csv")
    if os.path.exists(p) and os.path.getsize(p) > 10000:
        return p
    url = BASE.format(day)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = r.read()
    except Exception:
        return None
    if len(data) < 10000:
        return None
    open(p, "wb").write(data)
    return p

def load(day):
    p = fetch(day)
    if not p:
        return {}
    out = {}
    with open(p, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r.get("SctySrs", "").strip() != "A":
                continue
            try:
                c = float(r["ClsPric"]); v = float(r["TtlTrfVal"] or 0); q = float(r["TtlTradgVol"] or 0)
            except Exception:
                continue
            if c <= 0:
                continue
            out[r["TckrSymb"].strip()] = (c, q, v)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--end", required=True, help="YYYYMMDD of the session to score")
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--min-turnover-cr", type=float, default=5.0)
    a = ap.parse_args()

    end = datetime.date(int(a.end[:4]), int(a.end[4:6]), int(a.end[6:]))
    days = []
    d = end
    while len(days) < a.days and d > end - datetime.timedelta(days=int(a.days * 2)):
        if d.weekday() < 5:
            days.append(d.strftime("%Y%m%d"))
        d -= datetime.timedelta(days=1)
    days.reverse()

    series = {}
    got = 0
    for day in days:
        snap = load(day)
        if not snap:
            continue
        got += 1
        for sym, (c, q, v) in snap.items():
            series.setdefault(sym, []).append((day, c, q, v))

    if got < 25:
        print("only %d sessions fetched; need at least 25 for a 20-day volume average" % got)
        return 2

    last_day = days[-1]
    rows = []
    for sym, s in series.items():
        if s[-1][0] != last_day or len(s) < 25:
            continue
        closes = [x[1] for x in s]; vols = [x[2] for x in s]
        close, vol, turnover = s[-1][1], s[-1][2], s[-1][3]
        if close >= 1500 or turnover < a.min_turnover_cr * 1e7:
            continue
        v20 = sum(vols[-21:-1]) / 20 if len(vols) >= 21 else 0
        c20 = closes[-21] if len(closes) >= 21 else None
        c50 = sum(closes[-50:]) / min(50, len(closes))
        if not v20 or not c20:
            continue
        vol_ratio = vol / v20
        ret20 = (close / c20 - 1) * 100
        above50 = close > c50
        if above50 and ret20 > 0 and vol_ratio >= 1.2:
            rows.append((sym, close, ret20, vol_ratio, turnover / 1e7, close / c50 - 1))
    rows.sort(key=lambda r: -(r[2] * min(r[3], 4)))
    print("sessions used: %d, last %s, candidates: %d" % (got, last_day, len(rows)))
    print("%-12s %9s %8s %7s %8s %8s" % ("symbol", "close", "20d%", "volx", "turn cr", "vs50d%"))
    for r in rows[:25]:
        print("%-12s %9.2f %+8.2f %7.2f %8.1f %+8.2f" % r)
    return 0

if __name__ == "__main__":
    sys.exit(main())
