import scrapy

from book.items import BookItem
from book.parsers import parse_douban_books


class DoubanSpider(scrapy.Spider):
    """豆瓣图书标签页列表。默认抓「编程」标签，可用 -a start_url=... 覆盖。"""

    name = "douban"
    allowed_domains = ["book.douban.com"]
    start_urls = ["https://book.douban.com/tag/编程?start=0&type=S"]

    def __init__(self, start_url: str | None = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if start_url:
            self.start_urls = [start_url]

    def parse(self, response):
        books = parse_douban_books(response.text)
        self.logger.info("douban: 本页解析到 %d 本书", len(books))
        for meta in books:
            yield BookItem(source="douban", **meta)
        next_url = response.css(".paginator .next a::attr(href)").get()
        if next_url:
            yield response.follow(next_url, callback=self.parse)
