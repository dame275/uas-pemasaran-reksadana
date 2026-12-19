# Memo kendali: Pilot "Langkah Awal" (SIMULASI)
**Tujuan:** menentukan apakah pilot 6 bulan dilanjutkan, dikembangkan, atau dihentikan.

| Kondisi pemicu (pantau bulanan) | Tindakan |
|---|---|
| LTV/CAC < 1,5 setelah bulan ke-6 | HENTIKAN pilot |
| Churn bulanan > 5% dua bulan berturut-turut | Jeda akuisisi berbayar, perbaiki retensi |
| Utilisasi hari puncak >= 80% | Tambah kapasitas / geser jadwal debit |
| Keberhasilan transaksi hari gajian < 99,5% | Tahan kampanye jendela tgl 25-1 |
| Waktu respons pertama median > 2 jam | Tambah agen |

**Syarat lanjut (target validasi, SIMULASI):** CAC <= Rp60.000; churn <= 4%; dana/pengguna >= Rp8 juta; adopsi Rencana+ >= 10%.
**Asumsi paling rapuh:** bagian agen 0,40%/tahun, adopsi langganan 10%, CAC Rp60.000 (belum didukung data sekunder).
