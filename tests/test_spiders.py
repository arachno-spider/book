"""Spider 级测试：列表解析、翻页、首页 0 条保护。"""

import pytest
from scrapy.exceptions import CloseSpider
from scrapy.http import HtmlResponse, Request
from test_parsers import DOUBAN_HTML

from book.items import BookItem
from book.spiders.douban import DoubanSpider


def make_response(url: str, body: str, status: int = 200) -> HtmlResponse:
    return HtmlResponse(
        url=url,
        body=body.encode("utf-8"),
        encoding="utf-8",
        status=status,
        request=Request(url),
    )


def test_parse_yields_books():
    spider = DoubanSpider()
    out = list(spider.parse(make_response("https://book.douban.com/tag/编程?start=0&type=S", DOUBAN_HTML)))

    assert len(out) == 2
    assert all(isinstance(item, BookItem) for item in out)
    assert out[0]["author"] == "Randal E. Bryant"
    assert out[0]["publisher"] == "机械工业出版社"


def test_parse_follows_next_page():
    spider = DoubanSpider()
    html = DOUBAN_HTML + '<div class="paginator"><span class="next"><a href="?start=20&type=S">后页</a></span></div>'
    out = list(spider.parse(make_response("https://book.douban.com/tag/编程?start=0&type=S", html)))

    requests = [item for item in out if isinstance(item, Request)]
    assert len(requests) == 1
    assert "start=20" in requests[0].url
    assert requests[0].meta["page"] == 2


def test_empty_first_page_closes():
    spider = DoubanSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://book.douban.com/tag/编程?start=0&type=S", "<html></html>")))


def test_blocked_page_closes():
    spider = DoubanSpider()
    with pytest.raises(CloseSpider):
        list(spider.parse(make_response("https://book.douban.com/tag/编程?start=0&type=S", "", status=403)))
