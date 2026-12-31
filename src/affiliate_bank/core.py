"""Parse and audit a Markdown affiliate product bank.

A product bank is a Markdown file where each product is a level-2 heading
followed by free-form lines that may contain affiliate shortlinks, for
example::

    ## Contoh Produk
    - Toko: Contoh Shop
    - Link: https://s.shopee.co.id/AbCdEfGh

The audit never opens the links. It only reads the file, so running it can
never generate clicks on your own affiliate links.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field

SHORTLINK_RE = re.compile(r"https://s\.shopee\.co\.id/[A-Za-z0-9]+")
HEADING_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)


@dataclass
class Product:
    title: str
    links: list[str] = field(default_factory=list)


@dataclass
class AuditReport:
    products: list[Product]
    total_links: int
    unique_links: int
    duplicate_links: dict[str, int]
    duplicate_titles: dict[str, int]
    products_without_links: list[str]
    blocked_hits: dict[str, list[str]]

    @property
    def ok(self) -> bool:
        return not (
            self.duplicate_links or self.products_without_links or self.blocked_hits
        )


def parse_bank(text: str) -> list[Product]:
    """Split bank Markdown into products by level-2 headings."""
    matches = list(HEADING_RE.finditer(text))
    products: list[Product] = []
    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end]
        products.append(
            Product(title=match.group(1), links=SHORTLINK_RE.findall(body))
        )
    return products


def audit_bank(text: str, blocked_terms: list[str] | None = None) -> AuditReport:
    """Audit bank Markdown for duplicates, missing links, blocked products."""
    products = parse_bank(text)
    all_links = [link for product in products for link in product.links]
    link_counts = Counter(all_links)
    title_counts = Counter(p.title.strip().lower() for p in products)

    blocked_hits: dict[str, list[str]] = {}
    for term in blocked_terms or []:
        hits = [p.title for p in products if term.lower() in p.title.lower()]
        if hits:
            blocked_hits[term] = hits

    return AuditReport(
        products=products,
        total_links=len(all_links),
        unique_links=len(link_counts),
        duplicate_links={k: v for k, v in link_counts.items() if v > 1},
        duplicate_titles={k: v for k, v in title_counts.items() if v > 1},
        products_without_links=[p.title for p in products if not p.links],
        blocked_hits=blocked_hits,
    )


def render_report(report: AuditReport) -> str:
    lines = [
        f"Products: {len(report.products)}",
        f"Links: {report.total_links} total, {report.unique_links} unique",
    ]
    if report.duplicate_links:
        lines.append("Duplicate links:")
        lines += [f"  {link} x{count}" for link, count in sorted(report.duplicate_links.items())]
    if report.duplicate_titles:
        lines.append("Duplicate titles:")
        lines += [f"  {title} x{count}" for title, count in sorted(report.duplicate_titles.items())]
    if report.products_without_links:
        lines.append("Products without a shortlink:")
        lines += [f"  {title}" for title in report.products_without_links]
    if report.blocked_hits:
        lines.append("Blocked products found:")
        for term, titles in sorted(report.blocked_hits.items()):
            lines += [f"  [{term}] {title}" for title in titles]
    lines.append("OK" if report.ok else "Issues found")
    return "\n".join(lines)
