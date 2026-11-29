# book

图书垂直爬虫（Scrapy 2.x）。由原 `doubanbook`（2016 年，Scrapy 1.4 + Python 2）重命名并重写而来，
用于以后抓取各类图书站点，站内页面结构变化只需改 `book/parsers.py`。

- 默认 spider：`douban`（豆瓣图书标签页，默认「编程」标签）；
- 结果**每次运行覆盖**写入 `./data/<spider>.jsonl`（可用 `BOOK_OUT_DIR` 改目录）；
- 旧版代码保留在 git 历史中，`spider-Scrapy` 归档仓库里也有原始版本。

## 安装

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pip install -e . --no-deps --no-build-isolation
```

## 运行

```bash
scrapy crawl douban                                  # 默认「编程」标签
scrapy crawl douban -a start_url="https://book.douban.com/tag/小说?start=0&type=S"
scrapy list                                          # 查看已注册 spider
```

需要断点续跑/跨运行去重时加 `-s JOBDIR=.scrapy/douban`（此时保留已有输出并追加）。

## 数据字段

`BookItem`（`book/items.py`）：`source, title, url, pub, author, publisher, pub_year, price,
stars, rating, rating_people, description`。

`pub` 保留豆瓣原始字符串，`author/publisher/pub_year/price` 是按 ` / ` 拆出的结构化字段。

## 新增一个图书站点

1. `book/parsers.py` 加 `parse_<site>_books(html)`（纯函数）；
2. `book/spiders/<site>.py` 写 spider，列表页解析后 `yield BookItem(source="<site>", ...)`；
3. `tests/test_parsers.py` 用页面 fixture 补单测，`tests/test_spiders.py` 补翻页/0 条保护测试。

## 现状说明

- 豆瓣图书列表页结构与 2016 年相比基本可用，但豆瓣有反爬（频率限制/登录），请调低并发、加延迟；
- 首页解析到 0 条、或列表页返回 403/404 时会主动 `CloseSpider`；
- 项目只做列表页；如需详情页（简介、目录、评分分布），在 spider 里追加 `response.follow` 即可。

## 测试与 CI

```bash
pytest -q     # 解析层 + pipeline + spider
scrapy list   # 校验 spider 能加载
```

CI：`.github/workflows/ci.yml`（Python 3.11/3.12/3.13，`ruff` + `pytest --cov`）。
