import scrapy
from douban_scrapy.items import DoubanScrapyItem


class DoubanSpider(scrapy.Spider):
    name = "douban"
    allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250"]

    def parse(self, response):
        for item in response.xpath('//div[@class="item"]'):
            movie = DoubanScrapyItem()
            movie['title'] = item.xpath('.//span[@class="title"][1]/text()').get()
            movie['rating'] = item.xpath('.//span[@class="rating_num"]/text()').get()
            
            vote_text = item.xpath('.//div[@class="bd"]//span[contains(text(), "人评价")]/text()').get()
            movie['vote_count'] = vote_text.replace("人评价", "").strip() if vote_text else ""
            
            quote = item.xpath('.//p[@class="quote"]/span/text()').get()
            movie['quote'] = quote.strip() if quote else ""
            
            yield movie
        
        next_page = response.xpath('//span[@class="next"]/a/@href').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)