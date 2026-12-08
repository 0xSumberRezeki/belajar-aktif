"""Tes unittest untuk validator pustaka metode Belajar Aktif."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

AKAR_REPO = Path(__file__).resolve().parents[1]
JALUR_VALIDATOR = AKAR_REPO / "tools" / "periksa_metode.py"
JALUR_TEMPLATE = AKAR_REPO / "templates" / "metode.md"

spesifikasi = importlib.util.spec_from_file_location("periksa_metode", JALUR_VALIDATOR)
periksa_metode = importlib.util.module_from_spec(spesifikasi)
spesifikasi.loader.exec_module(periksa_metode)

ENTRI_LENGKAP = """## Metode Uji

- **Masalah:** Menguji validator.
- **Sumber:** https://github.com/contoh/repo
- **Pin:** 0123456789abcdef0123456789abcdef01234567
- **Klaim terverifikasi:** Klaim utama terbukti dari sumber primer.
- **Vonis audit:** Uji terbatas dengan syarat tertulis.
- **Persetujuan:** User menyetujui pada 2026-12-08.
- **Dipakai:** 3
- **Status:** aktif
"""


class TestPeriksaMetode(unittest.TestCase):
    """Kasus uji untuk fungsi periksa pada validator."""

    def test_entri_lengkap_lolos(self) -> None:
        """Satu entri dengan semua field wajib tidak menghasilkan masalah."""
        self.assertEqual(periksa_metode.periksa(ENTRI_LENGKAP), [])

    def test_dua_entri_lengkap_lolos(self) -> None:
        """Dua entri lengkap dalam satu berkas sama-sama lolos."""
        teks = ENTRI_LENGKAP + "\n" + ENTRI_LENGKAP.replace("Uji", "Kedua")
        self.assertEqual(periksa_metode.periksa(teks), [])

    def test_field_hilang_gagal(self) -> None:
        """Entri tanpa field Pin harus dilaporkan sebagai masalah."""
        teks = ENTRI_LENGKAP.replace("- **Pin:**", "- **Jepit:**")
        masalah = periksa_metode.periksa(teks)
        self.assertTrue(any("Pin" in butir for butir in masalah))

    def test_field_kosong_gagal(self) -> None:
        """Field yang ada tetapi kosong tetap dihitung masalah."""
        teks = ENTRI_LENGKAP.replace("**Status:** aktif", "**Status:**")
        masalah = periksa_metode.periksa(teks)
        self.assertTrue(any("Status" in butir for butir in masalah))

    def test_dipakai_bukan_angka_gagal(self) -> None:
        """Field Dipakai berisi teks bukan angka harus gagal."""
        teks = ENTRI_LENGKAP.replace("**Dipakai:** 3", "**Dipakai:** sering")
        masalah = periksa_metode.periksa(teks)
        self.assertTrue(any("Dipakai" in butir for butir in masalah))

    def test_tanpa_entri_gagal(self) -> None:
        """Berkas tanpa heading level 2 tidak punya entri yang sah."""
        masalah = periksa_metode.periksa("# Judul saja\n\nTanpa entri.\n")
        self.assertEqual(len(masalah), 1)

    def test_template_lolos(self) -> None:
        """Berkas template bawaan repo harus lolos validator."""
        teks = JALUR_TEMPLATE.read_text(encoding="utf-8")
        self.assertEqual(periksa_metode.periksa(teks), [])


if __name__ == "__main__":
    unittest.main()
