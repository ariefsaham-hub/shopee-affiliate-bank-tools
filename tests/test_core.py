from affiliate_bank.core import audit_bank, parse_bank

BANK = """# Bank Produk

## Sunscreen Contoh
- Link: https://s.shopee.co.id/AbCd1234

## Tas Contoh
- Link: https://s.shopee.co.id/EfGh5678
- Link cadangan: https://s.shopee.co.id/AbCd1234

## Produk Tanpa Link
- Toko: Contoh Shop
"""


def test_parse_bank():
    products = parse_bank(BANK)
    assert [p.title for p in products] == [
        "Sunscreen Contoh",
        "Tas Contoh",
        "Produk Tanpa Link",
    ]
    assert products[0].links == ["https://s.shopee.co.id/AbCd1234"]


def test_audit_finds_duplicates_and_missing():
    report = audit_bank(BANK)
    assert report.total_links == 3
    assert report.unique_links == 2
    assert report.duplicate_links == {"https://s.shopee.co.id/AbCd1234": 2}
    assert report.products_without_links == ["Produk Tanpa Link"]
    assert not report.ok


def test_audit_blocked_terms():
    report = audit_bank(BANK, blocked_terms=["sunscreen"])
    assert report.blocked_hits == {"sunscreen": ["Sunscreen Contoh"]}


def test_audit_clean_bank_is_ok():
    clean = "## A\nhttps://s.shopee.co.id/Aaaa1111\n\n## B\nhttps://s.shopee.co.id/Bbbb2222\n"
    report = audit_bank(clean)
    assert report.ok
    assert report.unique_links == 2
