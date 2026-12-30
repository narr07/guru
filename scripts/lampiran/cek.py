"""Pastikan setiap tautan unduhan ada berkasnya dan setiap berkas ditautkan. Jalankan: python scripts/lampiran/cek.py"""
import re
from pathlib import Path

akar = Path(__file__).resolve().parents[2]
teks = '\n'.join(p.read_text(encoding='utf-8') for p in (akar / 'content').rglob('*.md'))
tautan = set(re.findall(r'/unduhan/([\w.-]+)', teks))
berkas = {p.name for p in (akar / 'public' / 'unduhan').iterdir()}
assert tautan == berkas, f'tanpa berkas: {tautan - berkas}; belum ditautkan: {berkas - tautan}'
assert '](#)' not in teks, 'masih ada tautan kosong'
print(len(berkas), 'berkas, semua tertaut')
