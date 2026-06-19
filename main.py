"""
Main Web Scraping Project - Entry Point
Combines all scraping modules with a unified interface for easy access
"""

import sys
import os
from datetime import datetime
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraping.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Import scraper modules
from scraper_beautifulsoup import BeautifulSoupScraper
from scraper_advanced import AdvancedScraper, SeleniumScraper, DataValidator


def create_output_directories():
    """Create necessary output directories"""
    directories = ['output', 'data', 'logs']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        logger.info(f"Directory ready: {directory}")


def demo_quotes_scraping():
    """
    Demo 1: Scrape quotes using BeautifulSoup
    """
    print("\n" + "="*60)
    print("DEMO 1: Quotes Scraping with BeautifulSoup")
    print("="*60)
    
    try:
        scraper = BeautifulSoupScraper(base_url='http://quotes.toscrape.com/')
        quotes = scraper.scrape_quotes()
        
        if quotes:
            scraper.save_to_csv(quotes, 'output/quotes.csv')
            scraper.save_to_json(quotes, 'output/quotes.json')
            print(f"Successfully scraped {len(quotes)} quotes")
            print("\nSample quotes:")
            for quote in quotes[:3]:
                print(f"  - {quote['quote'][:60]}...")
                print(f"    Author: {quote['author']}")
        else:
            print("Failed to scrape quotes")
    except Exception as e:
        logger.error(f"Error in demo_quotes_scraping: {e}")
        print(f"Error: {e}")


def demo_books_scraping():
    """
    Demo 2: Scrape books using BeautifulSoup
    """
    print("\n" + "="*60)
    print("DEMO 2: Books Scraping with BeautifulSoup")
    print("="*60)
    
    try:
        scraper = BeautifulSoupScraper(base_url='http://books.toscrape.com/')
        books = scraper.scrape_books()
        
        if books:
            scraper.save_to_csv(books, 'output/books.csv')
            scraper.save_to_json(books, 'output/books.json')
            print(f"Successfully scraped {len(books)} books")
            print("\nSample books:")
            for book in books[:3]:
                print(f"  - {book['title']}")
                print(f"    Price: {book['price']}")
                print(f"    Rating: {book['rating']}")
        else:
            print("Failed to scrape books")
    except Exception as e:
        logger.error(f"Error in demo_books_scraping: {e}")
        print(f"Error: {e}")


def demo_advanced_scraping():
    """
    Demo 3: Advanced scraping with data validation
    """
    print("\n" + "="*60)
    print("DEMO 3: Advanced Scraping with Validation")
    print("="*60)
    
    try:
        scraper = AdvancedScraper()
        
        # Fetch with retry logic
        soup = scraper.scrape_with_retry('http://quotes.toscrape.com/')
        
        if soup:
            # Define selectors for extraction
            selectors = {
                'container': 'div.quote',
                'quote': 'span.text',
                'author': 'small.author',
            }
            
            # Extract structured data
            data = scraper.extract_structured_data(soup, selectors)
            print(f"Extracted {len(data)} records")
            
            # Validate and process
            validation_rules = {
                'quote': 'clean_text',
                'author': 'clean_text'
            }
            
            df = scraper.process_and_validate(data, validation_rules)
            scraper.save_data(df.to_dict('records'), 'output/validated_quotes.csv', 'csv')
            
            print("\nSample processed data:")
            print(df.head().to_string())
        else:
            print("Failed to fetch page")
    except Exception as e:
        logger.error(f"Error in demo_advanced_scraping: {e}")
        print(f"Error: {e}")


def demo_custom_scraping():
    """
    Demo 4: Custom scraping example with user-defined selectors
    """
    print("\n" + "="*60)
    print("DEMO 4: Custom Scraping Example")
    print("="*60)
    
    try:
        scraper = AdvancedScraper()
        
        # Scrape a custom website
        url = 'http://books.toscrape.com/'
        soup = scraper.scrape_with_retry(url)
        
        if soup:
            # Custom selectors for books.toscrape.com
            selectors = {
                'container': 'article.product_pod',
                'title': 'h3 a',
                'price': 'p.price_color',
                'availability': 'p.instock.availability',
                'rating': 'p.star-rating',
            }
            
            data = scraper.extract_structured_data(soup, selectors)
            print(f"Extracted {len(data)} books")
            
            # Save to multiple formats
            scraper.save_data(data, 'output/custom_books.csv', 'csv')
            scraper.save_data(data, 'output/custom_books.json', 'json')
            
            print("\nFirst 3 books:")
            for i, book in enumerate(data[:3], 1):
                print(f"{i}. {book.get('title', 'N/A')}")
        else:
            print("Failed to fetch page")
    except Exception as e:
        logger.error(f"Error in demo_custom_scraping: {e}")
        print(f"Error: {e}")


def print_menu():
    """Print interactive menu"""
    print("\n" + "="*60)
    print("WEB SCRAPING PROJECT - MAIN MENU")
    print("="*60)
    print("1. Scrape Quotes (BeautifulSoup)")
    print("2. Scrape Books (BeautifulSoup)")
    print("3. Advanced Scraping with Validation")
    print("4. Custom Scraping Example")
    print("5. Run All Demos")
    print("6. Exit")
    print("="*60)


def main():
    """
    Main entry point
    """
    print(f"\nWeb Scraping Project - Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Create output directories
    create_output_directories()
    
    # Interactive menu
    while True:
        print_menu()
        choice = input("Select an option (1-6): ").strip()
        
        if choice == '1':
            demo_quotes_scraping()
        elif choice == '2':
            demo_books_scraping()
        elif choice == '3':
            demo_advanced_scraping()
        elif choice == '4':
            demo_custom_scraping()
        elif choice == '5':
            print("\nRunning all demos...")
            demo_quotes_scraping()
            demo_books_scraping()
            demo_advanced_scraping()
            demo_custom_scraping()
        elif choice == '6':
            print("\nExiting... Thank you for using the Web Scraping Project!")
            break
        else:
            print("Invalid option. Please select 1-6.")
    
    print(f"\nProject ended at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("Application closed")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"Unexpected error: {e}")
        sys.exit(1)
