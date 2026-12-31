# Shopee Affiliate Bank Tools

Tool kecil untuk mengaudit **bank produk afiliasi** berbentuk file Markdown:
daftar produk yang masing-masing punya link afiliasi Shopee.

Lahir dari kebutuhan nyata: bank produk yang tumbuh sampai ribuan link gampang
sekali kemasukan link dobel, produk tanpa link, atau produk yang sudah tidak
boleh dipromosikan lagi. Tool ini mengecek semuanya dalam hitungan detik.

**Penting: tool ini hanya membaca file. Link tidak pernah dibuka/diklik,**
jadi menjalankannya tidak akan menghasilkan klik pada link afiliasi sendiri.

## Fitur

- Hitung total produk, total link, dan link unik
- Temukan link afiliasi yang dobel
- Temukan judul produk yang dobel
- Temukan produk yang belum punya shortlink
- Tandai produk terlarang lewat daftar `--block` (misalnya brand yang
  komisinya sudah dicabut)
- Exit code `1` kalau ada masalah, jadi bisa dipakai di script/CI

## Format bank

Setiap produk adalah heading level 2, isinya bebas:

```markdown
## Sunscreen Contoh SPF 50
- Toko: Contoh Beauty Shop
- Link: https://s.shopee.co.id/ContohSatu1

## Tas Bahu Contoh
- Toko: Contoh Fashion Shop
- Link: https://s.shopee.co.id/ContohDua22
```

Contoh lengkap ada di [`examples/bank-contoh.md`](examples/bank-contoh.md)
(data fiktif).

## Cara menjalankan

Butuh Python 3.10+. Tanpa dependensi eksternal.

```bash
git clone https://github.com/ariefsaham-hub/shopee-affiliate-bank-tools.git
cd shopee-affiliate-bank-tools
pip install -e .
affiliate-bank examples/bank-contoh.md
```

Output:

```text
Products: 2
Links: 2 total, 2 unique
OK
```

Audit bank sendiri, sekalian tandai produk yang tidak boleh masuk:

```bash
affiliate-bank BANK-PRODUK.md --block "BrandTerlarang" --block "ProdukDicabut"
```

Tanpa install juga bisa:

```bash
PYTHONPATH=src python -m affiliate_bank.cli BANK-PRODUK.md
```

## Tes

```bash
PYTHONPATH=src python -m pytest tests/
```

## Kontribusi

Lihat [CONTRIBUTING.md](CONTRIBUTING.md). Ide yang paling dicari: dukungan
format bank lain (CSV dari dashboard afiliasi), laporan JSON, dan cek
konsistensi harga/komisi.

## Lisensi

[MIT](LICENSE) © 2026 Muchamad Arief Rahmansyah
