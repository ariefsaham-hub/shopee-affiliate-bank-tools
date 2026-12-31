# Rilis v0.1.0 — rencana

Tag: `v0.1.0` · Judul: **v0.1.0 — Audit bank produk pertama**

## Release notes (siap tempel)

Rilis pertama Shopee Affiliate Bank Tools.

- Audit bank produk Markdown: total produk, total link, link unik
- Deteksi link dobel, judul dobel, produk tanpa shortlink
- Daftar produk terlarang lewat `--block`
- Exit code 1 bila ada masalah, siap dipakai di script/CI
- Link hanya dibaca, tidak pernah dibuka/diklik
- Tanpa dependensi eksternal, Python 3.10+

## Langkah rilis (di GitHub, setelah repo publik)

1. Pastikan `main` hijau: `PYTHONPATH=src python -m pytest tests/`
2. Releases → Draft a new release → tag `v0.1.0` dari `main`
3. Tempel release notes di atas, publish
