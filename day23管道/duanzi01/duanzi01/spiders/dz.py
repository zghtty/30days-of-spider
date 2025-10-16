import scrapy


class DzSpider(scrapy.Spider):
    name = 'dz'
    # allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']

    def parse(self, response, **kwargs):
        article_list = response.xpath('//article[@class="excerpt"]')
        data = {}
        for article in article_list:
            title = article.xpath('./header/h2/a/text()').extract()[0]
            con = article.xpath('./p[@class="note"]/text()').extract_first()
            data['title'] = title
            data['con'] = con
            yield data


'''
mysql> create database duanzi
    -> ;
Query OK, 1 row affected (0.08 sec)

mysql> use duanzi
Database changed
mysql> create table dz(
    -> title varchar(100),
    -> con text
    -> );
Query OK, 0 rows affected (0.14 sec)

select * from dz;
'''
