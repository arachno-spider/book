"""解析层单测：fixture 按豆瓣图书列表页结构编写。"""

from book.parsers import parse_douban_books

DOUBAN_HTML = """
<div id="subject_list">
  <ul>
    <li>
      <div class="pic"><a href="/subject/1/"><img src="cover.jpg" /></a></div>
      <div class="info">
        <h2><a href="/subject/1/" title="深入理解计算机系统">深入理解计算机系统</a></h2>
        <div class="pub">Randal E. Bryant / 机械工业出版社 / 2016-11 / 139.00元</div>
        <div class="star clearfix">
          <span class="rating-star allstar45"></span>
          <span class="rating_nums">9.2</span>
          <span class="pl">(1234人评价)</span>
        </div>
        <p>计算机科学经典教材。</p>
      </div>
    </li>
    <li>
      <div class="info">
        <h2><a href="/subject/2/" title="算法导论">算法导论</a></h2>
        <div class="pub">Thomas H. Cormen / 机械工业出版社 / 2012-12 / 128.00元</div>
        <div class="star clearfix">
          <span class="rating-star allstar40"></span>
          <span class="rating_nums">9.0</span>
          <span class="pl">(900人评价)</span>
        </div>
        <p>算法领域经典。</p>
      </div>
    </li>
  </ul>
</div>
"""


def test_parse_douban_books():
    books = parse_douban_books(DOUBAN_HTML, base="https://book.douban.com")
    assert len(books) == 2
    assert books[0] == {
        "title": "深入理解计算机系统",
        "url": "https://book.douban.com/subject/1/",
        "pub": "Randal E. Bryant / 机械工业出版社 / 2016-11 / 139.00元",
        "author": "Randal E. Bryant",
        "publisher": "机械工业出版社",
        "pub_year": "2016-11",
        "price": "139.00元",
        "stars": "4",
        "rating": "9.2",
        "rating_people": "(1234人评价)",
        "description": "计算机科学经典教材。",
    }
    assert books[1]["title"] == "算法导论"


def test_parse_douban_books_empty():
    assert parse_douban_books("<html></html>") == []
