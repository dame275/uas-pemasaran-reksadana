# Peluang Layanan Digital Investasi Reksa Dana Terencana (Pengantar Pemasaran, UAS 2026/2027)

Proyek pemasaran individual berbasis **data sekunder** (Jalur A: jasa/layanan digital), mencakup empat tahap: market intelligence, consumer insights & STP, strategi pemasaran, dan analitik-permintaan-operasi.

> **Semua angka berlabel SIMULASI adalah asumsi, bukan data riil.** Lihat [DISCLAIMER.md](DISCLAIMER.md).

## Pertanyaan dan keputusan
Apakah layanan investasi reksa dana terencana untuk pekerja usia 26-35 tahun layak dikejar?
**Keputusan: PERSEMPIT** (pilot terbatas dengan pemicu henti). Akuisisi berbayar ritel luas tidak layak (LTV/CAC 0,39); model terarah mendekati layak (2,24, di bawah ambang 3,0).

## Temuan pasar (data sekunder)
- SID reksa dana 19,19 juta (akhir 2025) -> 32,19 juta (29 Okt 2026), namun AUM turun (Rp658,69 T -> Rp620,53 T per Sep 2026). Perkiraan dana per SID turun sekitar 42%.
- Literasi pasar modal 17,78%, inklusi 1,34% (SNLIK 2025); penetrasi internet 81,72% (APJII 2026).
- Perbedaan definisi AUM antarsumber dicatat sebagai keterbatasan.

## Struktur repositori
| Path | Isi |
|---|---|
| `docs/laporan_proyek.docx` | Laporan lengkap (ekspor PDF dari Word setelah memperbarui Daftar Isi) |
| `workbook/dashboard.xlsx` | Dashboard: asumsi, unit economics, skenario, kapasitas, A/B, memo kendali, log sumber |
| `model/` | `params.py`, `unit_economics.py`, `skenario.py`, `ab_simulasi.py` |
| `data/` | `indikator_pasar.csv`, `log_sumber.csv`, `skenario_12bulan.csv` |
| `visual/` | Gambar 1-6 dan `make_charts.py` |
| `memo/memo_kendali.md` | Memo kendali satu halaman |
| `assets/` | Artikel edukatif, naskah video 60 detik, email pembuka |

## Cara menjalankan
```bash
pip install -r requirements.txt
cd model
python unit_economics.py   # LTV/CAC, payback, sensitivitas
python skenario.py         # skenario 12 bulan + kapasitas (menulis ../data/skenario_12bulan.csv)
python ab_simulasi.py      # A/B simulasi (benih acak 2026)
cd ../visual && python make_charts.py
```

## Metode singkat
Rumus: ARPU = dana x bagian agen / 12 + adopsi x harga; CM = ARPU - biaya variabel; CLV = CM / churn; LTV/CAC = CLV / CAC; payback = CAC / CM. Aktif(t) = Aktif(t-1) x (1-churn) + baru.

## Sumber
Daftar lengkap (APA 7, DOI/URL, tanggal akses, status verifikasi) ada di `workbook/dashboard.xlsx` sheet `Log_Sumber` dan `data/log_sumber.csv`.

## Keterbatasan
Parameter ekonomi/operasi adalah simulasi; SID bukan investor unik aktif; angka 2026 dapat direvisi; tidak ada data usia pada portofolio reksa dana; hasil A/B adalah simulasi dan bukan bukti efektivitas pesan.
