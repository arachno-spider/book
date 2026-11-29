"""解析层：豆瓣图书列表页 -> book 字典。"""

from __future__ import annotations

import re
from urllib.parse import urljoin

from bs4 import BeautifulSoup

DOUBAN_BASE = "https://book.douban.com"
STAR_RE = re.compile(r"(?:stars:|allstar)(\d)")


def _soup(html: str) -> BeautifulSoup:
    return BeautifulSoup(html, "lxml")


def _text(node) -> str:
    return node.get_text(" ", strip=True) if node is not None else ""


def parse_douban_books(html: str, base: str = DOUBAN_BASE) -> list[dict]:
    soup = _soup(html)
    books: list[dict] = []
    for info in soup.select("#subject_list ul li div.info"):
        link = info.select_one("h2 a")
        if link is None:
            continue
        href = (link.get("href") or "").strip()
        star_node = info.select_one("div.star span.rating-star") or info.select_one("div.star span")
        star_match = STAR_RE.search(" ".join(star_node.get("class") or [])) if star_node else None
        books.append(
            {
                "title": (link.get("title") or _text(link)).strip(),
                "url": urljoin(base, href) if href else None,
                "pub": _text(info.select_one("div.pub")),
                "stars": star_match.group(1) if star_match else None,
                "rating": _text(info.select_one("div.star span.rating_nums")),
                "rating_people": _text(info.select_one("div.star span.pl")),
                "description": _text(info.select_one("p")),
            }
        )
    return books
