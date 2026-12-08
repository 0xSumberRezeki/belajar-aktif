# AGENTS.md — Konteks Proyek Belajar Aktif

File konteks pendek untuk agen AI yang bekerja di repo ini (padanan
CLAUDE.md). Baca berkas ini sebelum mengubah apa pun.

## Ringkas

- **Belajar Aktif** — skill belajar aktif versi ketat untuk agen AI:
  ingatan dulu, verifikasi sumber primer, audit keamanan wajib, gerbang
  persetujuan user, uji terisolasi, hanya metode terbukti yang dicatat.
- Isi utama adalah dokumen prosedur (`SKILL.md` / `SKILL.id.md`); kode
  pendukung hanya validator pustaka metode, Python stdlib murni,
  Python ≥3.10, lisensi Apache-2.0.

## Berkas kunci

- `SKILL.md` — skill versi Inggris; `SKILL.id.md` — versi Indonesia.
  Keduanya harus selalu setara isinya; ubah satu, ubah yang lain.
- `templates/metode.md` — template pustaka metode (field Fase 7).
- `tools/periksa_metode.py` — validator kelengkapan entri metode.
- `tests/test_periksa_metode.py` — tes unittest untuk validator.

## Keputusan desain (jangan diubah tanpa persetujuan pemilik)

- Teks skill ditulis sendiri; konsep terinspirasi muse-active-learning
  (MIT) dengan kredit di `NOTICE.md` — jangan menyalin teks repo luar.
- Pagar ketat (audit wajib, berhenti total saat ditandai keamanan,
  gerbang ACC, uji terisolasi) adalah inti skill ini; jangan dilemahkan
  saat menyunting.
- Validator hanya memeriksa kelengkapan field, bukan kebenaran isi.

## Perintah penting

```bash
python3 -m unittest discover -s tests -v   # semua tes harus hijau
ruff check tools tests && ruff format --check tools tests
python3 tools/periksa_metode.py templates/metode.md
```

## Standar

- Ikuti standar kode rumah: PEP 8 + ruff, docstring Indonesia pada kode,
  tes hijau sebelum–sesudah perubahan.
- CI GitHub Actions menjalankan ruff + unittest pada setiap push/PR.
