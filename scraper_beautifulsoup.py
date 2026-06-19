"""
BeautifulSoup Web Scraper Module
Demonstrates web scraping using BeautifulSoup4 for extracting data from websites
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BeautifulSoupScraper:
    """
    A flexible web scraper using BeautifulSoup4
    """
    
    def __init__(self, base_url, headers=None):
        """
        Initialize the scraper
        
        Args:
            base_url (str): The URL to scrape
            headers (dict): Custom headers for the request
        """
        self.base_url = base_url
        self.headers = headers or {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session = requests.Session()
        
    def fetch_page(self, url):
        """
        Fetch webpage content
        
        Args:
            url (str): The URL to fetch
            
        Returns:
            BeautifulSoup object or None if request fails
        """
        try:
            response = self.session.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            logger.info(f"Successfully fetched: {url}")
            return BeautifulSoup(response.content, 'html.parser')
        except requests.RequestException as e:
            logger.error(f"Failed to fetch {url}: {e}")
            return None
    
    def scrape_quotes(self, url='http://quotes.toscrape.com/'):
        """
        Scrape quotes from quotes.toscrape.com
        
        Args:
            url (str): Target URL
            
        Returns:
            list: List of dictionaries containing quote data
        """
        quotes_data = []
        
        soup = self.fetch_page(url)
        if not soup:
            return quotes_data
        
        # Find all quote containers
        quote_elements = soup.find_all('div', class_='quote')
        
        for quote_elem in quote_elements:
            try:
                # Extract quote text
                quote_text = quote_elem.find('span', class_='text').get_text(strip=True)
                
                # Extract author
                author = quote_elem.find('small', class_='author').get_text(strip=True)
                
                # Extract tags
                tags = [tag.get_text(strip=True) for tag in quote_elem.find_all('a', class_='tag')]
                
                quotes_data.append({
                    'quote': quote_text,
                    'author': author,
                    'tags': ', '.join(tags),
                    'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                
            except AttributeError as e:
                logger.warning(f"Error parsing quote element: {e}")
                continue
        
        logger.info(f"Successfully scraped {len(quotes_data)} quotes")
        return quotes_data
    
    def scrape_books(self, url='http://books.toscrape.com/'):
        """
        Scrape book information from books.toscrape.com
        
        Args:
            url (str): Target URL
            
        Returns:
            list: List of dictionaries containing book data
        """
        books_data = []
        
        soup = self.fetch_page(url)
        if not soup:
            return books_data
        
        # Find all book containers
        book_elements = soup.find_all('article', class_='product_pod')
        
        for book_elem in book_elements:
            try:
                # Extract title
                title = book_elem.find('h3').find('a').get('title')
                
                # Extract price
                price = book_elem.find('p', class_='price_color').get_text(strip=True)
                
                # Extract availability
                availability = book_elem.find('p', class_='instock availability').get_text(strip=True)
                
                # Extract rating
                rating_class = book_elem.find('p', class_='star-rating').get('class')
                rating = rating_class[1] if len(rating_class) > 1 else 'N/A'
                
                books_data.append({
                    'title': title,
                    'price': price,
                    'availability': availability,
                    'rating': rating,
                    'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
                
            except (AttributeError, IndexError) as e:
                logger.warning(f"Error parsing book element: {e}")
                continue
        
        logger.info(f"Successfully scraped {len(books_data)} books")
        return books_data
    
    def scrape_with_pagination(self, base_url, max_pages=3, page_param='page'):
        """
        Scrape multiple pages with pagination
        
        Args:
            base_url (str): Base URL for scraping
            max_pages (int): Maximum pages to scrape
            page_param (str): Page parameter name
            
        Returns:
            list: Combined data from all pages
        """
        all_data = []
        
        for page in range(1, max_pages + 1):
            url = f"{base_url}?{page_param}={page}"
            logger.info(f"Scraping page {page}: {url}")
            
            soup = self.fetch_page(url)
            if not soup:
                break
            
            # Process page content (customize based on target site)
            # This is a template - modify based on specific website structure
            items = soup.find_all('div', class_='item')
            
            for item in items:
                all_data.append({
                    'content': item.get_text(strip=True)[:100],
                    'url': url,
                    'page': page,
                    'scraped_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })
            
            # Be respectful to servers - add delay between requests
            time.sleep(2)
        
        logger.info(f"Scraped total {len(all_data)} items from {max_pages} pages")
        return all_data
    
    def save_to_csv(self, data, filename):
        """
        Save scraped data to CSV file
        
        Args:
            data (list): List of dictionaries
            filename (str): Output filename
        """
        try:
            df = pd.DataFrame(data)
            df.to_csv(filename, index=False, encoding='utf-8')
            logger.info(f"Data saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving to CSV: {e}")
    
    def save_to_json(self, data, filename):
        """
        Save scraped data to JSON file
        
        Args:
            data (list): List of dictionaries
            filename (str): Output filename
        """
        try:
            df = pd.DataFrame(data)
            df.to_json(filename, orient='records', indent=2)
            logger.info(f"Data saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving to JSON: {e}")
    
    def save_to_excel(self, data, filename):
        """
        Save scraped data to Excel file
        
        Args:
            data (list): List of dictionaries
            filename (str): Output filename
        """
        try:
            df = pd.DataFrame(data)
            df.to_excel(filename, index=False, engine='openpyxl')
            logger.info(f"Data saved to {filename}")
        except Exception as e:
            logger.error(f"Error saving to Excel: {e}")


def main():
    """
    Main execution function demonstrating scraper usage
    """
    logger.info("Starting Web Scraper...")
    
    # Initialize scraper
    scraper = BeautifulSoupScraper(base_url='http://quotes.toscrape.com/')
    
    # Scrape quotes
    logger.info("Scraping quotes...")
    quotes = scraper.scrape_quotes()
    
    # Save quotes data
    if quotes:
        scraper.save_to_csv(quotes, 'output/quotes.csv')
        scraper.save_to_json(quotes, 'output/quotes.json')
        print(f"\nScraped {len(quotes)} quotes:")
        print(pd.DataFrame(quotes).head())
    
    # Scrape books
    logger.info("Scraping books...")
    books = scraper.scrape_books()
    
    # Save books data
    if books:
        scraper.save_to_csv(books, 'output/books.csv')
        print(f"\nScraped {len(books)} books:")
        print(pd.DataFrame(books).head())


if __name__ == '__main__':
    main()
