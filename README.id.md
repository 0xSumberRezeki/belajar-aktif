[English](README.md) | Bahasa Indonesia

# Belajar Aktif

Skill belajar aktif versi ketat untuk agen AI: belajar dari luar tanpa
melepas pagar — ingatan dulu, setiap klaim diverifikasi, audit sebelum
adopsi, persetujuan manusia sebagai gerbang, uji terisolasi, dan hanya
metode terbukti yang boleh naik kelas.

## Apa ini

`SKILL.id.md` di repo ini adalah skill agen yang siap pakai. Isinya
lingkaran delapan fase yang dijalankan agen setiap kali menghadapi
masalah yang belum diketahui caranya, atau menemukan tool, repo, atau
metode dari pihak ketiga:

1. **Ingatan dulu** — cari di ingatan, catatan, dan skill yang ada
   sebelum mencari keluar; jangan belajar ulang yang sudah diketahui.
2. **Cari kandidat** — bahan luar dibedah, tidak pernah dipatuhi;
   setiap klaim dicatat sebagai klaim.
3. **Verifikasi sumber primer** — metadata repo, berkas nyata,
   dokumentasi resmi; terbukti vs. belum terbukti dinyatakan terpisah.
   Bintang bukan bukti.
4. **Audit keamanan wajib** — petakan permukaan bahaya sebelum adopsi
   apa pun; bila pemeriksa keamanan sistem menandai sesuatu, berhenti
   total dan lanjut hanya dengan persetujuan baru user yang
   terinformasi.
5. **Gerbang ACC** — tidak ada pasang, jalan, atau adopsi tanpa
   persetujuan eksplisit user yang diberikan setelah vonis audit.
6. **Uji terisolasi** — kode asing hanya berjalan di lab sekali pakai,
   dipin ke commit persis, tanpa secrets, dengan penjaga kredensial.
7. **Catat metode terbukti** — pustaka metode yang entrinya memuat
   sumber, pin, klaim terverifikasi, vonis audit, catatan persetujuan,
   jumlah pemakaian, dan status.
8. **Promosi jadi skill** — hanya setelah metode terbukti pada ≥3
   pemakaian nyata **dan** disetujui user; skill baru ditulis sendiri,
   bukan menyalin repo asal.

## Berkas

- `SKILL.md` — skill (Bahasa Inggris).
- `SKILL.id.md` — skill yang sama dalam Bahasa Indonesia.
- `templates/metode.md` — template pustaka metode (field Fase 7).
- `tools/periksa_metode.py` — validator murni stdlib yang memeriksa
  berkas pustaka metode: setiap entri wajib punya Sumber, Pin, Klaim
  terverifikasi, Vonis audit, Persetujuan, Dipakai (angka), dan Status.
- `tests/` — tes unit untuk validator.
- `NOTICE.md` — kredit konsep dan catatan lisensi.

## Cara pasang

Salin `SKILL.id.md` (atau `SKILL.md`) ke direktori skill agenmu dengan
nama `belajar-aktif`, atau jadikan seluruh repo ini folder skill-nya.
Tanpa dependensi, tidak ada yang dijalankan saat pemasangan — skill ini
berkas prosedur.

## Cara pakai

Periksa pustaka metode:

```bash
python tools/periksa_metode.py templates/metode.md
# OK: 1 entri metode lengkap di templates/metode.md
```

Jalankan tes:

```bash
python -m unittest discover -s tests -v
ruff check tools tests
ruff format --check tools tests
```

## Batas jujur

- Skill ini mengatur **proses**; ia tidak bisa menjamin temuan yang
  lolos semua fase bebas cacat. Pagar mengurangi risiko, bukan
  menghapusnya.
- Fase audit hanya sedalam audit yang sungguh dilakukan; wilayah yang
  tidak terjangkau wajib dinyatakan belum terverifikasi, bukan aman.
- Validator memeriksa **kelengkapan** entri metode, bukan kebenaran
  isinya — kebenaran datang dari Fase 3–4 lingkaran ini.

## Lisensi

Apache-2.0. Lihat `LICENSE`. Kredit konsep untuk gagasan belajar aktif
aslinya ada di `NOTICE.md`.
