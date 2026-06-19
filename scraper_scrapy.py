"""
Scrapy-based Web Scraper Module
Demonstrates web scraping using Scrapy framework for large-scale data extraction
"""

import scrapy
from scrapy.crawler import CrawlerProcess
import pandas as pd
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class QuotesSpider(scrapy.Spider):
    """
    Scrapy spider for scraping quotes from quotes.toscrape.com
    """
    name = 'quotes_spider'
    allowed_domains = ['quotes.toscrape.com']
    start_urls = ['http://quotes.toscrape.com/']
    custom_settings = {
        'ROBOTSTXT_OBEY': True,
        'CONCURRENT_REQUESTS': 16,
        'DOWNLOAD_DELAY': 1,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    def __init__(self, *args, **kwargs):
        super(QuotesSpider, self).__init__(*args, **kwargs)
        self.quotes_data = []
    
    def parse(self, response):
        """
        Parse quote pages
        """
        # Extract quotes from current page
        for quote in response.css('div.quote'):
            item = {
                'quote': quote.css('span.text::text').get(),
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('a.tag::text').getall(),
                'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.quotes_data.append(item)
            yield item
        
        # Follow pagination links
        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)
    
    def closed(self, reason):
        """
        Called when the spider is closed
        """
        self.logger.info(f"Spider closed: {reason}")


class BooksSpider(scrapy.Spider):
    """
    Scrapy spider for scraping books from books.toscrape.com
    """
    name = 'books_spider'
    allowed_domains = ['books.toscrape.com']
    start_urls = ['http://books.toscrape.com/']
    custom_settings = {
        'ROBOTSTXT_OBEY': True,
        'CONCURRENT_REQUESTS': 16,
        'DOWNLOAD_DELAY': 1,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    def parse(self, response):
        """
        Parse book pages
        """
        # Extract books from current page
        for book in response.css('article.product_pod'):
            item = {
                'title': book.css('h3 a::attr(title)').get(),
                'price': book.css('p.price_color::text').get(),
                'availability': book.css('p.instock.availability::text').getall()[-1],
                'rating': book.css('p.star-rating::attr(class)').get().split()[-1],
                'url': response.url,
                'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            yield item
        
        # Follow pagination links
        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, self.parse)


class MultiSiteSpider(scrapy.Spider):
    """
    Scrapy spider for scraping multiple sites
    """
    name = 'multi_site_spider'
    custom_settings = {
        'ROBOTSTXT_OBEY': True,
        'CONCURRENT_REQUESTS': 8,
        'DOWNLOAD_DELAY': 2,
        'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    def __init__(self, urls=None, *args, **kwargs):
        super(MultiSiteSpider, self).__init__(*args, **kwargs)
        self.start_urls = urls or ['http://quotes.toscrape.com/', 'http://books.toscrape.com/']
    
    def parse(self, response):
        """
        Generic parser for multiple sites
        """
        item = {
            'url': response.url,
            'title': response.css('title::text').get(),
            'description': response.css('meta[name="description"]::attr(content)').get(),
            'all_text': ' '.join(response.css('body ::text').getall())[:500],
            'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        yield item


class ScrapyScraperManager:
    """
    Manager class for running Scrapy spiders
    """
    
    def __init__(self):
        self.process = None
    
    def run_quotes_spider(self):
        """
        Run quotes spider
        """
        self.process = CrawlerProcess({
            'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'ROBOTSTXT_OBEY': True,
            'DOWNLOAD_DELAY': 1,
            'CONCURRENT_REQUESTS': 16,
            'LOG_LEVEL': 'INFO'
        })
        
        self.process.crawl(QuotesSpider)
        self.process.start()
    
    def run_books_spider(self):
        """
        Run books spider
        """
        self.process = CrawlerProcess({
            'USER_AGENT': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'ROBOTSTXT_OBEY': True,
            'DOWNLOAD_DELAY': 1,
            'CONCURRENT_REQUESTS': 16,
            'LOG_LEVEL': 'INFO'
        })
        
        self.process.crawl(BooksSpider)
        self.process.start()


def main():
    """
    Main execution function
    """
    manager = ScrapyScraperManager()
    
    print("Running Quotes Spider...")
    # Uncomment to run: manager.run_quotes_spider()
    
    print("Running Books Spider...")
    # Uncomment to run: manager.run_books_spider()


if __name__ == '__main__':
    main()
