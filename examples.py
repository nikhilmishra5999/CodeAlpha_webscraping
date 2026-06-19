"""
Example usage scenarios for the Web Scraping Project
Demonstrates practical implementations of the scraper modules
"""

import logging
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

from scraper_beautifulsoup import BeautifulSoupScraper
from scraper_advanced import AdvancedScraper, SeleniumScraper, DataValidator
from utils import FileManager, DataProcessor, Statistics, URLManager
from config import get_website_config, get_config


def example_1_basic_quotes():
    """
    Example 1: Basic web scraping with BeautifulSoup
    Scrapes quotes from quotes.toscrape.com
    """
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Web Scraping - Quotes")
    print("="*70)
    
    try:
        # Initialize scraper
        scraper = BeautifulSoupScraper(base_url='http://quotes.toscrape.com/')
        
        # Scrape quotes
        logger.info("Starting to scrape quotes...")
        quotes = scraper.scrape_quotes()
        
        if quotes:
            logger.info(f"Successfully scraped {len(quotes)} quotes")
            
            # Initialize file manager
            file_manager = FileManager()
            
            # Save in multiple formats
            file_manager.save_csv(quotes, 'quotes_example1.csv')
            file_manager.save_json(quotes, 'quotes_example1.json')
            
            # Display sample
            print(f"\nScraped {len(quotes)} quotes")
            print("\nFirst 3 quotes:")
            for i, quote in enumerate(quotes[:3], 1):
                print(f"\n{i}. Quote: {quote['quote'][:60]}...")
                print(f"   Author: {quote['author']}")
                print(f"   Tags: {quote['tags'][:50]}...")
        else:
            logger.error("Failed to scrape quotes")
            
    except Exception as e:
        logger.error(f"Error in example_1: {e}")
        print(f"Error: {e}")


def example_2_books_with_processing():
    """
    Example 2: Scrape books and process the data
    Demonstrates data processing and statistics
    """
    print("\n" + "="*70)
    print("EXAMPLE 2: Books Scraping with Data Processing")
    print("="*70)
    
    try:
        # Initialize scraper
        scraper = BeautifulSoupScraper(base_url='http://books.toscrape.com/')
        
        # Scrape books
        logger.info("Starting to scrape books...")
        books = scraper.scrape_books()
        
        if books:
            logger.info(f"Successfully scraped {len(books)} books")
            
            # Data processing
            processor = DataProcessor()
            
            # Remove duplicates
            unique_books = processor.remove_duplicates(books, key='title')
            logger.info(f"After removing duplicates: {len(unique_books)} books")
            
            # Get statistics
            stats = Statistics.get_summary(unique_books)
            print(f"\nScraped {stats['total_records']} books")
            print(f"Fields: {stats['fields']}")
            
            # Group by availability
            availability_stats = Statistics.count_by_field(unique_books, 'availability')
            print(f"\nBooks by availability:")
            for status, count in availability_stats.items():
                print(f"  {status}: {count}")
            
            # Group by rating
            rating_groups = processor.group_by(unique_books, 'rating')
            print(f"\nBooks by rating:")
            for rating, books_list in rating_groups.items():
                print(f"  {rating}: {len(books_list)} books")
            
            # Save processed data
            file_manager = FileManager()
            file_manager.save_json(unique_books, 'books_example2.json')
            file_manager.save_csv(unique_books, 'books_example2.csv')
            
        else:
            logger.error("Failed to scrape books")
            
    except Exception as e:
        logger.error(f"Error in example_2: {e}")
        print(f"Error: {e}")


def example_3_advanced_with_validation():
    """
    Example 3: Advanced scraping with retry logic and data validation
    """
    print("\n" + "="*70)
    print("EXAMPLE 3: Advanced Scraping with Validation")
    print("="*70)
    
    try:
        # Initialize advanced scraper
        scraper = AdvancedScraper()
        
        # Scrape with retry logic
        url = 'http://quotes.toscrape.com/'
        logger.info(f"Scraping {url} with retry logic...")
        soup = scraper.scrape_with_retry(url, max_retries=3)
        
        if soup:
            # Define selectors
            selectors = {
                'container': 'div.quote',
                'quote': 'span.text',
                'author': 'small.author',
            }
            
            # Extract structured data
            data = scraper.extract_structured_data(soup, selectors)
            logger.info(f"Extracted {len(data)} records")
            
            # Validate and process
            validation_rules = {
                'quote': 'clean_text',
                'author': 'clean_text'
            }
            
            df = scraper.process_and_validate(data, validation_rules)
            
            # Display results
            print(f"\nProcessed {len(df)} records")
            print("\nSample validated data:")
            print(df[['quote', 'author']].head(3).to_string())
            
            # Save results
            scraper.save_data(df.to_dict('records'), 'quotes_validated_example3.csv', 'csv')
            
        else:
            logger.error("Failed to fetch page")
            
    except Exception as e:
        logger.error(f"Error in example_3: {e}")
        print(f"Error: {e}")


def example_4_url_management():
    """
    Example 4: URL management and validation
    """
    print("\n" + "="*70)
    print("EXAMPLE 4: URL Management")
    print("="*70)
    
    try:
        url_manager = URLManager()
        
        # Test URLs
        test_urls = [
            'http://quotes.toscrape.com/',
            'https://books.toscrape.com/',
            'invalid-url',
            'www.example.com',
            '/relative/path'
        ]
        
        print("URL Validation Results:")
        for url in test_urls:
            is_valid = url_manager.is_valid_url(url)
            normalized = url_manager.normalize_url(url) if not is_valid else url
            domain = url_manager.get_domain(url)
            print(f"  URL: {url}")
            print(f"    Valid: {is_valid}")
            print(f"    Domain: {domain}")
            print()
            
    except Exception as e:
        logger.error(f"Error in example_4: {e}")
        print(f"Error: {e}")


def example_5_data_merging():
    """
    Example 5: Merge data from multiple sources
    """
    print("\n" + "="*70)
    print("EXAMPLE 5: Data Merging and Filtering")
    print("="*70)
    
    try:
        processor = DataProcessor()
        
        # Sample datasets
        dataset1 = [
            {'id': 1, 'name': 'Product A', 'price': 100, 'category': 'Electronics'},
            {'id': 2, 'name': 'Product B', 'price': 200, 'category': 'Books'},
        ]
        
        dataset2 = [
            {'id': 3, 'name': 'Product C', 'price': 150, 'category': 'Electronics'},
            {'id': 4, 'name': 'Product D', 'price': 50, 'category': 'Accessories'},
        ]
        
        # Merge datasets
        merged = processor.merge_datasets([dataset1, dataset2])
        logger.info(f"Merged {len(dataset1)} + {len(dataset2)} = {len(merged)} records")
        
        print(f"\nMerged {len(merged)} records from 2 datasets")
        
        # Filter by category
        electronics = processor.filter_data(merged, {'category': 'Electronics'})
        print(f"Electronics: {len(electronics)} products")
        
        # Sort by price
        sorted_data = processor.sort_data(merged, 'price', reverse=True)
        print(f"\nTop 2 most expensive products:")
        for item in sorted_data[:2]:
            print(f"  {item['name']}: ${item['price']}")
        
        # Extract specific fields
        names = processor.extract_fields(merged, ['name', 'price'])
        print(f"\nExtracted {len(names)} name-price pairs")
        
    except Exception as e:
        logger.error(f"Error in example_5: {e}")
        print(f"Error: {e}")


def example_6_file_operations():
    """
    Example 6: File management operations
    """
    print("\n" + "="*70)
    print("EXAMPLE 6: File Operations")
    print("="*70)
    
    try:
        file_manager = FileManager()
        
        # Sample data
        sample_data = [
            {'title': 'Item 1', 'value': 100},
            {'title': 'Item 2', 'value': 200},
            {'title': 'Item 3', 'value': 150},
        ]
        
        # Save files
        print("\nSaving files...")
        file_manager.save_json(sample_data, 'example_data.json')
        file_manager.save_csv(sample_data, 'example_data.csv')
        
        # Load files
        print("Loading files...")
        loaded_json = file_manager.load_json('example_data.json')
        loaded_csv = file_manager.load_csv('example_data.csv')
        
        print(f"Loaded from JSON: {len(loaded_json)} records")
        print(f"Loaded from CSV: {len(loaded_csv)} records")
        
        # List files
        files = file_manager.list_files()
        print(f"\nFiles in output directory: {len(files)}")
        for filename in files[-5:]:  # Show last 5 files
            print(f"  - {filename}")
            
    except Exception as e:
        logger.error(f"Error in example_6: {e}")
        print(f"Error: {e}")


def example_7_config_usage():
    """
    Example 7: Using configuration system
    """
    print("\n" + "="*70)
    print("EXAMPLE 7: Configuration System")
    print("="*70)
    
    try:
        # Get specific website config
        quotes_config = get_website_config('quotes')
        books_config = get_website_config('books')
        
        print("\nQuotes Website Config:")
        print(f"  Base URL: {quotes_config['base_url']}")
        print(f"  Description: {quotes_config['description']}")
        print(f"  Selectors: {quotes_config['selectors']}")
        
        print("\nBooks Website Config:")
        print(f"  Base URL: {books_config['base_url']}")
        print(f"  Description: {books_config['description']}")
        
        # Get general config
        config = get_config('scraping')
        print(f"\nScraping Config:")
        print(f"  Timeout: {config['timeout']}s")
        print(f"  Max Retries: {config['max_retries']}")
        print(f"  Delay between requests: {config['delay_between_requests']}s")
        
    except Exception as e:
        logger.error(f"Error in example_7: {e}")
        print(f"Error: {e}")


def main():
    """
    Run all examples
    """
    print("\n" + "="*70)
    print("WEB SCRAPING PROJECT - EXAMPLES")
    print("="*70)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Run examples
    example_1_basic_quotes()
    example_2_books_with_processing()
    example_3_advanced_with_validation()
    example_4_url_management()
    example_5_data_merging()
    example_6_file_operations()
    example_7_config_usage()
    
    print("\n" + "="*70)
    print(f"Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*70)


if __name__ == '__main__':
    main()
