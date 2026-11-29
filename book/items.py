"""图书数据模型。"""

import scrapy


class BookItem(scrapy.Item):
    source = scrapy.Field()  # douban
    title = scrapy.Field()
    url = scrapy.Field()
    pub = scrapy.Field()  # 作者 / 出版社 / 出版年 / 定价
    stars = scrapy.Field()
    rating = scrapy.Field()
    rating_people = scrapy.Field()
    description = scrapy.Field()
