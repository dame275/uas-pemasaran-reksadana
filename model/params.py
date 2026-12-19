"""Parameter SIMULASI (bukan data riil). Sama dengan sheet 'Asumsi' pada workbook."""
SCENARIOS = {
    "A_ritel_luas": dict(cac=120_000, churn=0.06, aum=5e6, adopt=0.08, price=29_000),
    "Rendah": dict(cac=90_000, churn=0.06, aum=5e6, adopt=0.06, price=39_000),
    "Dasar":  dict(cac=60_000, churn=0.04, aum=8e6, adopt=0.10, price=39_000),
    "Tinggi": dict(cac=45_000, churn=0.03, aum=11e6, adopt=0.14, price=39_000),
}
TAKE = 0.004           # bagian agen dari biaya kelola per tahun (asumsi)
VAR_COST = 1_200       # Rp per pengguna per bulan
MARKETING = 150e6      # Rp per bulan
FIXED = 180e6          # Rp per bulan
TX_PER_USER = 1.2      # transaksi per pengguna per bulan
PAYDAY_SHARE = 0.35    # porsi transaksi di jendela gajian
PAYDAY_DAYS = 3
CAPACITY_DAY = 5000    # transaksi per hari
TICKETS_PER_USER = 0.15
TICKETS_PER_AGENT = 600
