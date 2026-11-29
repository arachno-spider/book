import scrapy
from scrapy.exceptions import CloseSpider

from book.items import BookItem
from book.parsers import parse_douban_books


class DoubanSpider(scrapy.Spider):
    """豆瓣图书标签页列表。默认抓「编程」标签，可用 -a start_url=... 覆盖。"""

    name = "douban"
    allowed_domains = ["book.douban.com"]
    start_urls = ["https://book.douban.com/tag/编程?start=0&type=S"]
    handle_httpstatus_list = [403, 404]

    def __init__(self, start_url: str | None = None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if start_url:
            self.start_urls = [start_url]

    def parse(self, response):
        if response.status in (403, 404):
            raise CloseSpider(f"豆瓣图书列表页被拦截或不存在：HTTP {response.status}")

        books = parse_douban_books(response.text)
        self.logger.info("douban: 本页解析到 %d 本书", len(books))
        if not books and response.meta.get("page", 1) == 1:
            raise CloseSpider("豆瓣图书首页未解析到数据，可能被登录/风控拦截或选择器已失效")

        for meta in books:
            yield BookItem(source="douban", **meta)

        next_url = response.css(".paginator .next a::attr(href)").get()
        if next_url:
            yield response.follow(
                next_url,
                callback=self.parse,
                meta={"page": response.meta.get("page", 1) + 1},
            )
