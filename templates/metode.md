# Pustaka Metode

Satu entri per metode, dipisah heading level 2 (`##`). Setiap entri wajib
punya field: Sumber, Pin, Klaim terverifikasi, Vonis audit, Persetujuan,
Dipakai (angka), dan Status. Periksa berkas ini dengan:

```bash
python tools/periksa_metode.py templates/metode.md
```

## Nama metode contoh

- **Masalah:** Masalah yang diselesaikan metode ini.
- **Sumber:** https://github.com/contoh/repo
- **Pin:** 0123456789abcdef0123456789abcdef01234567
- **Klaim terverifikasi:** Klaim utama terbukti dari README repo; klaim
  kecepatan belum terbukti.
- **Vonis audit:** Uji terbatas dengan syarat tertulis (tanpa secrets,
  lab sekali pakai).
- **Persetujuan:** User menyetujui uji terisolasi pada 2026-12-08.
- **Dipakai:** 0
- **Status:** aktif
