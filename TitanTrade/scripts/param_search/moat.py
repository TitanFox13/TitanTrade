"""The sector leaders, held — "the biggest moat in each sector" (Decision 114 research, 2026-12-14).

The operator's idea: find the company with the biggest moat in each sector, buy all of them, hold them for years.
What the research already holds: the wide-moat fund lagged SPY by 1.7 pp/yr over 2016 – 2026 (Decision 075 addendum),
the most profitable large companies picked from filings were the decade's giants with no alpha left after size
(Decision 076 and its addendum), and the fifty largest names beat SPY this decade on size alone. Not tested: *one*
leader per sector, held. The published prior (Arnott & Wu, "The Winners Curse: Too Big to Succeed?", 2012, twelve
sectors): 59 % of US sector leaders by market value lagged their own sector in the following year and about two
thirds over the following decade, by about 3 pp/yr.

A moat cannot be read off a filing, so the test fixes two mechanical stand-ins before the run and judges no other:
  L1  the biggest — the largest market value in its sector (dominance);
  L2  the most profitable giant — among the five largest in the sector, the highest operating profitability over
      total assets averaged over the last three fiscal years filed (at least two; a denominator buybacks cannot
      shrink, Decision 076's lesson); the largest where none of the five can be scored.

Data, all in hand but one small fetch: the stage-1 pipeline of Decision 076 (the point-in-time S&P 500 2016 →, 742
names with the delisted ones, dividend-adjusted; SEC filings with their dates; shares outstanding × close = market
value). Sectors: Kenneth French's twelve industries from each filer's SIC code (the SEC's submissions API, one GET
per filer — ``--fetch``; French's published ``Siccodes12`` ranges). The SIC is the filer's current one, not point in
time — reported, not fixable on free data. A member without a market value or a SIC code cannot be a leader and is
left out of the sector portfolios; the coverage is printed.

Design, fixed before the first run:
  - yearly on the first session of January (primary; the idea names no calendar) and of July (secondary, the filing
    convention of the earlier stages); one name per sector, the sectors equal-weighted (twelve names, 8.3 % each);
    costs 0.05 % a side on the turnover; window from the first rebalance in 2017 to the end of the data
    (2026-10-12), split 2022-01-01, every headline through 2025-12-31 beside full;
  - the like-for-like benchmark, "the sectors": every sector's eligible members weighted by market value, the twelve
    sectors equal-weighted, rebalanced the same way — the same seats, the whole sector in each instead of one name;
  - controls: the second and the third largest in each sector; placebo A = one of the five largest per sector drawn
    at random, placebo B = any member of the sector drawn at random, 200 draws each, re-drawn at every rebalance
    (January anchor);
  - "hold": the January 2017 leaders bought once in equal parts and never touched (a name that leaves the data goes
    to cash); and the published test on our data — every yearly leader against its own sector over the following
    year and the following five years (cohorts 2017 … 2021).

Pre-registered hypotheses (the expected numbers were written before the first run):
  M1  vs SPY: the twelve leaders lag SPY by 0 … 3 pp/yr over the window and are not ahead in both halves — eleven of
      the twelve seats sit in sectors the decade did not reward, however good the technology seat.
  M2  like for like: L1 against "the sectors" −1.5 … +1.5 pp/yr, inside both placebo bands (10th … 90th percentile);
      the choice of the leader adds nothing a random large member does not.
  M3  the first seat is not special: the second and third largest land within ±2 pp/yr of the largest, in no order.
  M4  the profitable giant: L2 within ±1.5 of L1 and inside placebo A's band.
  M5  held and never touched: the 2017 basket within ±2 pp/yr of the yearly re-pick; by the end the largest position
      is over 25 % of it (twelve equal bets become one or two). The published test: at least half of the leader-years
      lag their own sector over the following year, at least half of the leader-cohorts over five years.
  M6  the ride: volatility 0.9 … 1.1 of SPY's, a worst fall about SPY's, a worst calendar year 5 … 12 points behind.
  M7  the book: dip 20 / SPMO 60 / leaders 20 and dip 40 / SPMO 40 / leaders 20 against the live book over the same
      window: −0.6 … +0.3 pp/yr; the bar (both halves and through 2025 better, Sharpe no lower) is not met.

The verdict, written first:
  - the family is two lines × two anchors; the leaderboard is never read, and a line that passes on one anchor only
    has not passed;
  - a line (L1 or L2) *passes* only if on both anchors it (i) beats SPY in both halves and through 2025 and
    (ii) beats "the sectors" in both halves; and on the January anchor it ranks above the 90th percentile of both
    placebos on the full window and above their medians in both halves; and (iii) one of its two pre-named sleeves
    meets M7's bar on both anchors;
  - a pass is not a proposal: this window is the decade that paid the largest companies most, so a pass sends the
    idea to an era extension first (the 2010 – 2016 leaders from the filings, their prices from Tiingo, the published
    century) on the operator's go — nothing is proposed for the book from this run alone;
  - anything else: closed — no sleeve, the knowledge kept (who the leaders were, what the seat was worth).
Nothing live changes either way.

Amendment, written after the first run and committed before the second (2026-12-23). The first run (commit 7ddb9f6)
is void: its table of leaders showed the market value was not one. "Shares outstanding × close" on this data
multiplies unadjusted share counts by split- and dividend-adjusted closes (Apple $142bn for $610bn in January 2017,
Amazon $18bn for $360bn, GE $1,213bn for $275bn after its reverse split), takes one class of a multi-class company
(Visa, Berkshire) or finds no count at all (Alphabet, Exxon), and passes a mis-scaled count straight through (Garmin
at $7.6 trillion was "the biggest" in business equipment, Yum in shops). Fixed where every caller reads it —
``qualpick.cap_matrix`` now takes the public float from the 10-K's cover (dollars, every share class, a stated
date), rolls it to the rebalance date with the name's own price and takes the median of the last three filings
(``fetch_sec_facts.py --floats``). A float leaves out the shares insiders hold, as the index's own weights do. The
raw field has its own defects, taken out in ``qualpick.load_floats`` before any result was looked at: figures
entered in the wrong unit, either way (a float over 300 times the year's revenue or assets, or under 1 % of the
revenue, is rescaled or dropped — 127 of 9,057 figures), one filer under two tickers (Alphabet), and two sector
leaders whose filings sit under a predecessor registrant (Exxon, Disney). Renamed and delisted tickers without an
SEC file stay out, as the design above already says (Facebook before 2022 among them). One blind spot is left and
is the January anchor's alone: at its first rebalance the latest floats are dated mid-2015, before the price data
begins, so they are rolled from January 2016 and miss the second half of 2015; the July anchor has no such gap.
Nothing else changes: the two stand-ins, the sectors, the anchors, the controls, M1 – M7 with their expected numbers
and the verdict rule stand as written above. The first run's verdict line ("closed") is not a result and is not
reported as one. The same defect reaches the value-weighted lines of Decision 076 and its addendum; they are re-run
on the corrected values and recorded with this Decision.

Run from TitanTrade/: uv run --with numpy python -I scripts/param_search/moat.py --fetch   (once: the SIC codes)
                      uv run --with numpy python -I scripts/param_search/moat.py
"""
import datetime
import io
import json
import os
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import carry  # noqa: E402
import datasets  # noqa: E402
import master  # noqa: E402
import screens  # noqa: E402
from fetch_sec_facts import UA, get  # noqa: E402
from putwrite import cut, fmt, hdr, score  # noqa: E402
from qualpick import FACTS, annual_records, cap_matrix, load_floats  # noqa: E402
from qualpick2 import score_opa  # noqa: E402

THROUGH, SPLIT, DRAWS = "2025-12-31", "2022-01-01", 200
SICF, SIC12 = f"{datasets.S}/external/sec_sic.json", f"{datasets.S}/external/french/Siccodes12.txt"
L1, L2, SECT = "L1 the biggest in each sector", "L2 the most profitable of the five largest", "the sectors (like for like)"
SLEEVES = ("dip 20 / SPMO 60 / leaders 20", "dip 40 / SPMO 40 / leaders 20")


def fetch():
    """French's twelve-industry SIC ranges and each filer's SIC code (about six requests a second, the SEC's fair-access
    User-Agent of fetch_sec_facts.py). Re-running fetches only what is missing."""
    import urllib.request
    if not os.path.exists(SIC12):
        req = urllib.request.Request("https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Siccodes12.zip", headers={"User-Agent": UA["User-Agent"]})
        with urllib.request.urlopen(req, timeout=60) as r:
            zipfile.ZipFile(io.BytesIO(r.read())).extractall(os.path.dirname(SIC12))
    sic = json.load(open(SICF)) if os.path.exists(SICF) else {}
    for f in sorted(os.listdir(FACTS)):
        s = f[:-5]
        if f == "manifest.json" or s in sic:
            continue
        try:
            sic[s] = int(get(f"https://data.sec.gov/submissions/CIK{int(json.load(open(f'{FACTS}/{f}'))['cik']):010d}.json").get("sic") or 0)
        except Exception as exc:  # noqa: BLE001 — left out of the cache, so the next run retries it
            print(f"  {s}: {exc}")
        time.sleep(0.15)
    json.dump(sic, open(SICF, "w"))
    print(f"SIC codes for {sum(1 for v in sic.values() if v)} of {len(sic)} filers → {SICF}")


def sectors12():
    """[(name, [(lo, hi), …])] from French's Siccodes12.txt; the last, 'Other', lists no range and takes the rest."""
    out = []
    for line in open(SIC12, encoding="latin-1"):
        p = line.split()
        if len(p) >= 2 and p[0].isdigit():
            out.append((p[1], []))
        elif p and "-" in p[0] and p[0].replace("-", "").isdigit():
            lo, hi = p[0].split("-"); out[-1][1].append((int(lo), int(hi)))
    assert len(out) == 12 and out[-1][0] == "Other", out
    return out


def sector_of(sic, table):
    for k, (_, ranges) in enumerate(table):
        if any(lo <= sic <= hi for lo, hi in ranges):
            return k
    return len(table) - 1 if sic else -1   # no SIC code → no sector


def main():
    mkt, member = screens.load_universe(); dates = mkt.dates; P = mkt.names; T, N = P.shape
    table = sectors12(); K = len(table); sicmap = json.load(open(SICF))
    recs = {}
    for s in mkt.name_list:
        p = f"{FACTS}/{s}.json"
        if os.path.exists(p):
            recs[s] = annual_records(json.load(open(p))["facts"])
    sec = np.array([sector_of(sicmap.get(s, 0), table) for s in mkt.name_list])
    rebs = {a: [i for i in screens.rebalance_dates(dates, "Y", a) if dates[i] >= "2017-01-01"] for a in (1, 7)}
    floats = load_floats(recs); caps = {a: cap_matrix(mkt, floats, rebs[a]) for a in (1, 7)}
    elig = {a: {t: member[t] & ~np.isnan(P[t]) & ~np.isnan(P[t - 252]) & np.isfinite(caps[a][t]) & (caps[a][t] > 0) & (sec >= 0) for t in rebs[a]} for a in (1, 7)}

    def order(a, t, k):
        """The sector's eligible members, the largest market value first."""
        idx = np.nonzero(elig[a][t] & (sec == k))[0]; return idx[np.argsort(-caps[a][t][idx], kind="stable")]

    def opa3(s, D):
        r = recs.get(s) or {}; floor = (datetime.date.fromisoformat(D) - datetime.timedelta(days=4 * 365 + 183)).isoformat()
        x = [score_opa(r[e]) for e in sorted(e for e, v in r.items() if v["filed"] < D)[-3:] if e >= floor]
        x = [v for v in x if np.isfinite(v)]
        return float(np.mean(x)) if len(x) >= 2 else np.nan

    def nth(a, n):
        return {t: np.array([o[n] for k in range(K) if len(o := order(a, t, k)) > n]) for t in rebs[a]}

    def profitable(a):
        out = {}
        for t in rebs[a]:
            pick = []
            for k in range(K):
                o = order(a, t, k)[:5]
                if len(o):
                    sc = np.array([opa3(mkt.name_list[j], dates[t]) for j in o]); pick.append(o[int(np.nanargmax(sc))] if np.isfinite(sc).any() else o[0])
            out[t] = np.array(pick)
        return out

    def random_pick(a, rng, top):
        return {t: np.array([rng.choice(o[:top] if top else o) for k in range(K) if len(o := order(a, t, k))]) for t in rebs[a]}

    def sectors(a, only=None):
        """Every sector weighted by market value, the sectors equal-weighted (``only`` = one sector alone)."""
        picks, W = {}, np.full((T, N), np.nan)
        for t in rebs[a]:
            ks = [k for k in (range(K) if only is None else [only]) if len(order(a, t, k))]; p = []
            for k in ks:
                o = order(a, t, k); W[t, o] = caps[a][t][o] / caps[a][t][o].sum() / len(ks); p.extend(o.tolist())
            picks[t] = np.array(p, dtype=int)
        return picks, W

    def run(a, picks, W=None):
        PM = np.full((T, N), np.nan)
        for t, p in picks.items():
            PM[t, p] = 1.0
        c, spyc, d, to = screens.simulate(mkt, member, None, 10 ** 6, "Y", 2017, a, score_matrix=PM, weights=W)
        return c[1:] / c[:-1] - 1, spyc[1:] / spyc[:-1] - 1, d, to

    t0 = rebs[1][0]
    print(f"=== universe {N} names; a market value and a sector for {elig[1][t0].sum()} of {member[t0].sum()} members at {dates[t0]}, {elig[1][rebs[1][-1]].sum()} of {member[rebs[1][-1]].sum()} at {dates[rebs[1][-1]]}")
    print("    members per sector at the first rebalance: " + ", ".join(f"{table[k][0]} {len(order(1, t0, k))}" for k in range(K)))
    for t in (t0, rebs[1][-1]):   # the check the first run lacked: are the largest three of each sector the companies one would name?
        print(f"    the three largest per sector at {dates[t]}, $bn: " + "; ".join(f"{table[k][0]} " + ", ".join(f"{mkt.name_list[j]} {caps[1][t][j] / 1e9:,.0f}" for j in order(1, t, k)[:3]) for k in range(K)))
    print("\n=== the leaders, January (L1 the biggest / L2 the most profitable of the five largest where it differs)")
    prof = {a: profitable(a) for a in (1, 7)}
    for t in rebs[1]:
        row = []
        for k in range(K):
            o = order(1, t, k)
            if len(o):
                b = mkt.name_list[o[0]]; q = mkt.name_list[[j for j in prof[1][t] if sec[j] == k][0]]; row.append(f"{table[k][0]} {b}" + (f"/{q}" if q != b else ""))
        print(f"  {dates[t][:4]}: " + ", ".join(row))

    # ---------------- M1 – M4, M6: the lines, both anchors ----------------
    res = {}
    for a in (1, 7):
        sp, sw = sectors(a)
        lines = {L1: run(a, nth(a, 0)), L2: run(a, prof[a]), "the second largest in each sector": run(a, nth(a, 1)), "the third largest in each sector": run(a, nth(a, 2)), SECT: run(a, sp, sw)}
        rs, d = lines[L1][1], lines[L1][2]; bench = lines[SECT][0]; res[a] = dict(lines=lines, rs=rs, d=d, bench=bench)
        print(f"\n=== anchor {a} ({d[0]} → {d[-1]}): vs SPY, and like for like vs the sectors; '→2025' through {THROUGH}")
        print(hdr(False).replace("| roll3", "| roll3 | →2025 | turnover"))
        for label, (r, _, _, to) in lines.items():
            print(fmt(label + " vs SPY", score(r, rs, d, SPLIT), None) + f" | {score(r, rs, d, SPLIT, through=THROUGH)['excess']:+6.2%} | {to:4.0%}/yr")
            if label != SECT:
                print(fmt("    … vs the sectors", score(r, bench, d, SPLIT), None) + f" | {score(r, bench, d, SPLIT, through=THROUGH)['excess']:+6.2%} |")

    # ---------------- the placebos (January): is the leader better than a random large member, a random member? ----------------
    R = res[1]; rng = np.random.default_rng(114); band = {}
    print(f"\n=== placebos, January, {DRAWS} draws each, judged vs the sectors")
    for name, top in (("A: one of the five largest per sector, at random", 5), ("B: any member of the sector, at random", None)):
        draws = [score(run(1, random_pick(1, rng, top))[0], R["bench"], R["d"], SPLIT) for _ in range(DRAWS)]
        ex, isx, oosx = (np.array([x[k] for x in draws]) for k in ("excess", "is", "oos")); band[name] = {}
        print(f"  {name}: full median {np.median(ex):+.2%} [p10 {np.percentile(ex, 10):+.2%} … p90 {np.percentile(ex, 90):+.2%}], first half median {np.median(isx):+.2%}, second {np.median(oosx):+.2%}")
        for label in (L1, L2):
            s = score(R["lines"][label][0], R["bench"], R["d"], SPLIT)
            band[name][label] = (np.mean(s["excess"] > ex), s["is"] > np.median(isx), s["oos"] > np.median(oosx))
            print(f"    {label}: {s['excess']:+.2%} is above {band[name][label][0]:.0%} of the draws (first half above the median: {'yes' if band[name][label][1] else 'no'}, second: {'yes' if band[name][label][2] else 'no'})")

    # ---------------- M5: held and never touched; the published test on our data ----------------
    def hold(ta, picks, tb):
        v = np.full(len(picks), 1 / len(picks)); cash = 0.0; curve = [1.0]
        for t in range(ta + 1, tb + 1):
            r = P[t, picks] / P[t - 1, picks]; ok = np.isfinite(r); v[ok] *= r[ok]
            for i in np.nonzero(~ok & (v > 0))[0]:
                if np.all(np.isnan(P[t:min(t + 5, T), picks[i]])):
                    cash += v[i]; v[i] = 0.0   # the series ended: its last value becomes cash
            curve.append(v.sum() + cash)
        return np.array(curve), v, cash
    lead = nth(1, 0); c, v, cash = hold(t0, lead[t0], T - 1); rh = c[1:] / c[:-1] - 1
    print("\n=== M5 — the January 2017 leaders, bought once in equal parts and never touched")
    print(hdr(False).replace("| roll3", "| roll3 | →2025"))
    print(fmt("the 2017 leaders, never touched vs SPY", score(rh, R["rs"], R["d"], SPLIT), None) + f" | {score(rh, R['rs'], R['d'], SPLIT, through=THROUGH)['excess']:+6.2%}")
    print(fmt("    … vs the yearly re-pick (L1)", score(rh, R["lines"][L1][0], R["d"], SPLIT), None))
    w = v / (v.sum() + cash); o = np.argsort(-w)
    print("  the basket at the end: " + ", ".join(f"{mkt.name_list[lead[t0][i]]} {w[i]:.0%}" for i in o) + (f", cash {cash / (v.sum() + cash):.0%}" if cash else ""))

    lvl = {}
    for k in range(K):
        r = run(1, *sectors(1, only=k))[0]; lvl[k] = np.concatenate([[1.0], np.cumprod(1 + r)])   # the sector's level from t0
    def last_price(j, t):
        while np.isnan(P[t, j]):
            t -= 1
        return P[t, j]
    def gaps(step):
        out = []
        for i in range(len(rebs[1]) - step):
            ta, tb = rebs[1][i], rebs[1][i + step]
            for k in range(K):
                o = order(1, ta, k)
                if len(o):
                    lr = last_price(o[0], tb) / P[ta, o[0]]; sr = lvl[k][tb - t0] / lvl[k][ta - t0]; out.append(lr ** (1 / step) - sr ** (1 / step))
        return np.array(out)
    for step, what in ((1, "the following year"), (5, "the following five years (cohorts 2017 … 2021)")):
        g = gaps(step)
        print(f"  the leader against its own sector over {what}: {np.mean(g < 0):.0%} of {len(g)} lag; the gap per year, median {np.median(g):+.1%}, mean {np.mean(g):+.1%}")

    # ---------------- M7: the sleeve ----------------
    dec, _ = carry.sets(); _, dd, spy_lvl, rd, bear_d, _, _ = dec; e_d = carry.exposure(bear_d, master.shock_flags(spy_lvl, -0.07, 10, 20)); ok7 = {}
    print("\n=== M7 — the sleeve against the book over the same window (the bar: both halves and through 2025 better, Sharpe no lower)")
    print(hdr(False).replace("| roll3", "| roll3 | →2025"))
    for a in (1, 7):
        for label in (L1, L2):
            rq, _, da, _ = res[a]["lines"][label]; qmap = dict(zip(da[1:], rq)); dq = np.nan_to_num(np.array([qmap.get(t, np.nan) for t in dd[1:]]))
            dcut, x = cut(dd, {"dip": rd["dip"], "mom": rd["mom"], "spy": rd["mkt"], "q": dq, "e": e_d}, da[0], dd[-1]); book = x["e"] * (0.4 * x["dip"] + 0.6 * x["mom"])
            sb = score(book, x["spy"], dcut, SPLIT); tb = score(book, x["spy"], dcut, SPLIT, through=THROUGH)
            print(fmt(f"anchor {a}: the book, {dcut[0]} →", sb, None) + f" | {tb['excess']:+6.2%}")
            for sub, core in zip(SLEEVES, (0.2 * x["dip"] + 0.6 * x["mom"] + 0.2 * x["q"], 0.4 * x["dip"] + 0.4 * x["mom"] + 0.2 * x["q"])):
                s = score(x["e"] * core, x["spy"], dcut, SPLIT); t2 = score(x["e"] * core, x["spy"], dcut, SPLIT, through=THROUGH)
                print(fmt(f"  {sub} [{label[:2]}]", s, None) + f" | {t2['excess']:+6.2%}")
                ok7[(a, label, sub)] = s["is"] > sb["is"] and s["oos"] > sb["oos"] and t2["excess"] > tb["excess"] and s["sharpe"] >= sb["sharpe"]

    # ---------------- the verdict, by the rule written first ----------------
    print("\n=== the verdict")
    passed = False
    for label in (L1, L2):
        spy_ok = sect_ok = True
        for a in (1, 7):
            r, rs, d, bench = res[a]["lines"][label][0], res[a]["rs"], res[a]["d"], res[a]["bench"]
            s = score(r, rs, d, SPLIT); vsec = score(r, bench, d, SPLIT)
            spy_ok &= s["is"] > 0 and s["oos"] > 0 and score(r, rs, d, SPLIT, through=THROUGH)["excess"] > 0
            sect_ok &= vsec["is"] > 0 and vsec["oos"] > 0
        placebo_ok = all(b[label][0] > 0.9 and b[label][1] and b[label][2] for b in band.values())
        sleeve_ok = any(all(ok7[(a, label, sub)] for a in (1, 7)) for sub in SLEEVES)
        passed |= spy_ok and sect_ok and placebo_ok and sleeve_ok
        print(f"  {label}: beats SPY in both halves and through 2025 on both anchors: {'yes' if spy_ok else 'no'}; beats the sectors in both halves on both anchors: {'yes' if sect_ok else 'no'}; "
              f"above both placebos: {'yes' if placebo_ok else 'no'}; a sleeve meets the bar on both anchors: {'yes' if sleeve_ok else 'no'}")
    print("  → " + ("a line PASSES — not a proposal: the era extension (2010 – 2016) is the next step, on the operator's go" if passed else "closed — no sleeve; the knowledge is kept"))


if __name__ == "__main__":
    fetch() if "--fetch" in sys.argv else main()
