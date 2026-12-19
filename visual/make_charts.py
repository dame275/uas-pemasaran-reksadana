"""Membuat Gambar 4-6 dari model. Gambar 1-3 adalah visual statis (lihat laporan)."""
import sys; sys.path.insert(0, "../model")
import matplotlib.pyplot as plt
from skenario import run
cols = {"Rendah": "#C8742B", "Dasar": "#2F5E9E", "Tinggi": "#2E6B34"}
fig, ax = plt.subplots(1, 3, figsize=(14, 3.8))
for k in cols:
    rows, _, _ = run(k); m = [r["bulan"] for r in rows]
    ax[0].plot(m, [r["aktif"]/1000 for r in rows], color=cols[k], label=k)
    ax[1].plot(m, [r["kumulatif"]/1e9 for r in rows], color=cols[k], label=k)
    ax[2].plot(m, [r["utilisasi"]*100 for r in rows], color=cols[k], label=k)
ax[0].set_title("Pengguna aktif (ribu)"); ax[1].set_title("Laba/rugi kumulatif (Rp miliar)"); ax[2].set_title("Utilisasi hari puncak (%)")
ax[2].axhline(80, ls="--", color="gray")
for a in ax: a.set_xlabel("Bulan"); a.legend()
plt.tight_layout(); plt.savefig("skenario_simulasi.png", dpi=150)
