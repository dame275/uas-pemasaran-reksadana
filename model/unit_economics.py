"""Unit economics per pengguna aktif (SIMULASI).
ARPU = dana*take/12 + adopsi*harga ; CM = ARPU - biaya variabel
CLV = CM / churn ; LTV/CAC = CLV / CAC ; Payback = CAC / CM"""
from params import *

def unit_economics(cac, churn, aum, adopt, price, take=TAKE, var=VAR_COST):
    arpu_fee = aum * take / 12
    arpu_sub = adopt * price
    arpu = arpu_fee + arpu_sub
    cm = arpu - var
    life = 1 / churn
    clv = cm * life
    return dict(arpu=arpu, cm=cm, life=life, clv=clv, ltv_cac=clv / cac, payback=cac / cm)

if __name__ == "__main__":
    for name, p in SCENARIOS.items():
        u = unit_economics(**p)
        print(f"{name:14s} ARPU={u['arpu']:.0f} CM={u['cm']:.0f} CLV={u['clv']:.0f} "
              f"LTV/CAC={u['ltv_cac']:.2f} payback={u['payback']:.1f} bln")
    print("\nSensitivitas LTV/CAC (Dasar): baris=churn, kolom=CAC")
    cacs = [40000, 60000, 80000, 100000, 120000]
    base = SCENARIOS["Dasar"]
    print("churn  " + "  ".join(f"{c:>7}" for c in cacs))
    for ch in [0.03, 0.04, 0.05, 0.06, 0.08]:
        row = [unit_economics(**{**base, "cac": c, "churn": ch})["ltv_cac"] for c in cacs]
        print(f"{ch:>5.0%}  " + "  ".join(f"{v:7.2f}" for v in row))
