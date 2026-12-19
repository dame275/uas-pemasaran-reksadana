"""Skenario permintaan 12 bulan + beban kapasitas (SIMULASI)."""
import csv
from params import *
from unit_economics import unit_economics

def run(name):
    p = SCENARIOS[name]; u = unit_economics(**p)
    new = MARKETING / p["cac"]; act = 0; cum = 0; rows = []
    for m in range(1, 13):
        act = act * (1 - p["churn"]) + new
        rev = act * u["arpu"]; var = act * VAR_COST
        profit = rev - var - FIXED - MARKETING; cum += profit
        peak = act * TX_PER_USER * PAYDAY_SHARE / PAYDAY_DAYS
        rows.append(dict(bulan=m, baru=new, aktif=act, pendapatan=rev, laba=profit, kumulatif=cum,
                         transaksi_puncak=peak, utilisasi=peak / CAPACITY_DAY,
                         tiket=act * TICKETS_PER_USER, agen=act * TICKETS_PER_USER / TICKETS_PER_AGENT))
    steady = new / p["churn"]
    bep = (FIXED + MARKETING) / u["cm"]
    return rows, steady, bep

if __name__ == "__main__":
    out = []
    for name in ["Rendah", "Dasar", "Tinggi"]:
        rows, steady, bep = run(name)
        r = rows[-1]
        print(f"{name:7s} aktif12={r['aktif']:,.0f} stabil={steady:,.0f} impas={bep:,.0f} "
              f"kum12=Rp{r['kumulatif']/1e9:.2f} M util12={r['utilisasi']:.0%} agen={r['agen']:.1f}")
        out += [dict(skenario=name, **x) for x in rows]
    with open("../data/skenario_12bulan.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=out[0].keys()); w.writeheader(); w.writerows(out)
