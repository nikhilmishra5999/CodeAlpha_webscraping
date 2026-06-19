# Web Scraping Project - CodeAlpha Data Analytics Internship

## Project Overview

This comprehensive web scraping project demonstrates practical data extraction techniques using Python. The project showcases multiple approaches to collecting data from websites, including BeautifulSoup for static content, Scrapy for large-scale scraping, and Selenium for JavaScript-rendered pages.

## Table of Contents

1. [Features](#features)
2. [Project Structure](#project-structure)
3. [Installation](#installation)
4. [Usage](#usage)
5. [Modules](#modules)
6. [Examples](#examples)
7. [Best Practices](#best-practices)
8. [Troubleshooting](#troubleshooting)
9. [Resources](#resources)

## Features

- BeautifulSoup-based scraping for static HTML content
- Scrapy framework for large-scale web scraping
- Selenium WebDriver for JavaScript-rendered content
- Data validation and cleaning utilities
- Multiple output formats (CSV, JSON, Excel)
- Error handling and retry logic
- Comprehensive logging
- Pagination support
- Rate limiting and respectful scraping

## Project Structure

```
CodeAlpha_webscraping/
├── main.py                      # Main entry point with interactive menu
├── scraper_beautifulsoup.py     # BeautifulSoup-based scraper
├── scraper_scrapy.py            # Scrapy-based scraper
├── scraper_advanced.py          # Advanced scraping techniques
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
├── output/                      # Output data directory
│   ├── quotes.csv
│   ├── quotes.json
│   ├── books.csv
│   └── books.json
├── data/                        # Raw data storage
└── logs/                        # Application logs
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Google Chrome browser (for Selenium examples)

### Step 1: Clone or Download the Project

```bash
cd CodeAlpha_webscraping
```

### Step 2: Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install the following packages:
- beautifulsoup4: HTML parsing
- requests: HTTP requests
- pandas: Data manipulation
- lxml: XML/HTML processing
- selenium: Browser automation
- webdriver-manager: Automatic WebDriver management
- matplotlib: Data visualization
- openpyxl: Excel file support

### Step 4: Verify Installation

```bash
python main.py
```

## Usage

### Method 1: Interactive Menu

Run the main script to access the interactive menu:

```bash
python main.py
```

Options:
1. Scrape Quotes - Extract quotes from quotes.toscrape.com
2. Scrape Books - Extract books from books.toscrape.com
3. Advanced Scraping - Use retry logic and validation
4. Custom Scraping - Example with custom selectors
5. Run All Demos - Execute all examples
6. Exit - Close the application

### Method 2: Import as Module

```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper(base_url='http://quotes.toscrape.com/')
quotes = scraper.scrape_quotes()
scraper.save_to_csv(quotes, 'output/quotes.csv')
```

### Method 3: Command Line Arguments

```bash
# Scrape specific website
python scraper_beautifulsoup.py

# Run with logging
python scraper_beautifulsoup.py --log-level DEBUG

# Specify output format
python scraper_beautifulsoup.py --output json
```

## Modules

### 1. scraper_beautifulsoup.py

Core module for BeautifulSoup-based scraping.

Classes:
- `BeautifulSoupScraper`: Main scraper class

Key Methods:
- `fetch_page(url)`: Fetch and parse webpage
- `scrape_quotes(url)`: Extract quotes data
- `scrape_books(url)`: Extract books data
- `scrape_with_pagination(base_url, max_pages)`: Handle paginated content
- `save_to_csv(data, filename)`: Export to CSV
- `save_to_json(data, filename)`: Export to JSON
- `save_to_excel(data, filename)`: Export to Excel

Example:
```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper('http://quotes.toscrape.com/')
quotes = scraper.scrape_quotes()
scraper.save_to_csv(quotes, 'output/quotes.csv')
```

### 2. scraper_advanced.py

Advanced scraping techniques and utilities.

Classes:
- `DataValidator`: Data cleaning and validation
- `SeleniumScraper`: JavaScript-rendered content
- `AdvancedScraper`: Advanced scraping features

Key Methods:
- `scrape_dynamic_content(url)`: Handle JavaScript content
- `scrape_with_scroll(url, max_scrolls)`: Handle infinite scroll
- `extract_structured_data(soup, selectors)`: Extract using CSS selectors
- `process_and_validate(data)`: Clean and validate data

Example:
```python
from scraper_advanced import AdvancedScraper

scraper = AdvancedScraper()
soup = scraper.scrape_with_retry('http://example.com')
data = scraper.extract_structured_data(soup, {
    'container': 'div.item',
    'title': 'h2',
    'price': 'span.price'
})
```

### 3. scraper_scrapy.py

Scrapy-based spiders for large-scale scraping.

Classes:
- `QuotesSpider`: Quotes scraper
- `BooksSpider`: Books scraper
- `MultiSiteSpider`: Multi-site scraper

Example:
```python
from scraper_scrapy import ScrapyScraperManager

manager = ScrapyScraperManager()
manager.run_quotes_spider()
```

## Examples

### Example 1: Basic Quotes Scraping

```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper(base_url='http://quotes.toscrape.com/')
quotes = scraper.scrape_quotes()

for quote in quotes[:5]:
    print(f"Quote: {quote['quote']}")
    print(f"Author: {quote['author']}")
    print(f"Tags: {quote['tags']}")
    print("---")
```

### Example 2: Books Scraping with Pagination

```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper(base_url='http://books.toscrape.com/')
books = scraper.scrape_books()

import pandas as pd
df = pd.DataFrame(books)
print(df.head(10))
print(f"Total books scraped: {len(df)}")
```

### Example 3: Advanced Scraping with Validation

```python
from scraper_advanced import AdvancedScraper

scraper = AdvancedScraper()
soup = scraper.scrape_with_retry('http://quotes.toscrape.com/')

selectors = {
    'container': 'div.quote',
    'quote': 'span.text',
    'author': 'small.author'
}

data = scraper.extract_structured_data(soup, selectors)
df = scraper.process_and_validate(data)
scraper.save_data(df.to_dict('records'), 'output/quotes.csv', 'csv')
```

### Example 4: JavaScript-Rendered Content

```python
from scraper_advanced import SeleniumScraper
from bs4 import BeautifulSoup

scraper = SeleniumScraper(headless=True)
soup = scraper.scrape_dynamic_content('http://example-js-site.com')

if soup:
    # Parse content
    items = soup.find_all('div', class_='item')
    print(f"Found {len(items)} items")

scraper.close()
```

### Example 5: Custom Website Scraping

```python
from scraper_advanced import AdvancedScraper

scraper = AdvancedScraper()
url = 'http://your-target-website.com'

soup = scraper.scrape_with_retry(url, max_retries=3)

# Define custom selectors for your target site
selectors = {
    'container': 'div.product',
    'name': 'h2.product-name',
    'price': 'span.product-price',
    'description': 'p.description',
    'url': 'a.product-link'
}

data = scraper.extract_structured_data(soup, selectors)
scraper.save_data(data, 'output/products.csv', 'csv')
```

## Best Practices

### 1. Respect Robots.txt

Always check the website's robots.txt file:

```python
from scraper_beautifulsoup import BeautifulSoupScraper

# The scraper automatically respects robots.txt
scraper = BeautifulSoupScraper(base_url='http://example.com')
```

### 2. Rate Limiting

Add delays between requests to avoid overwhelming servers:

```python
import time
for item in items:
    # Process item
    time.sleep(2)  # Wait 2 seconds between requests
```

### 3. User Agent Headers

Always include proper User-Agent headers:

```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
response = requests.get(url, headers=headers)
```

### 4. Error Handling

Implement robust error handling:

```python
try:
    soup = scraper.fetch_page(url)
    if soup:
        # Process data
        pass
except Exception as e:
    logger.error(f"Error scraping {url}: {e}")
```

### 5. Data Validation

Always validate and clean scraped data:

```python
from scraper_advanced import DataValidator

validator = DataValidator()
clean_text = validator.clean_text(raw_text)
```

### 6. Logging

Use logging for debugging and monitoring:

```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Starting scraper...")
```

### 7. Backup Data

Save raw data before processing:

```python
# Save raw HTML
with open('raw_data.html', 'w') as f:
    f.write(soup.prettify())
```

## Troubleshooting

### Issue 1: Connection Timeout

Problem: Request times out when accessing website

Solution:
```python
response = requests.get(url, timeout=10)  # Increase timeout
```

### Issue 2: 403 Forbidden Error

Problem: Server rejects requests

Solution:
```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Referer': 'https://www.google.com'
}
response = requests.get(url, headers=headers)
```

### Issue 3: JavaScript Not Rendering

Problem: BeautifulSoup cannot parse JavaScript content

Solution: Use Selenium instead
```python
from scraper_advanced import SeleniumScraper

scraper = SeleniumScraper(headless=True)
soup = scraper.scrape_dynamic_content(url)
```

### Issue 4: Chrome Driver Issues

Problem: WebDriver fails to start

Solution: Reinstall webdriver-manager
```bash
pip install --upgrade webdriver-manager
```

### Issue 5: Memory Issues with Large Datasets

Problem: Application runs out of memory

Solution: Process data in chunks
```python
batch_size = 1000
for i in range(0, len(data), batch_size):
    batch = data[i:i + batch_size]
    # Process batch
```

## Resources

### Documentation

- BeautifulSoup: https://www.crummy.com/software/BeautifulSoup/
- Scrapy: https://scrapy.org/
- Selenium: https://selenium.dev/
- Requests: https://docs.python-requests.org/
- Pandas: https://pandas.pydata.org/

### Learning Resources

- BeautifulSoup Tutorial: https://www.crummy.com/software/BeautifulSoup/bs4/doc/
- Scrapy Tutorial: https://docs.scrapy.org/en/latest/intro/tutorial.html
- Web Scraping Ethics: https://www.cloudflare.com/learning/bots/web-scraper/
- Regular Expressions: https://regexr.com/

### Sample Websites for Practice

- Quotes: http://quotes.toscrape.com/
- Books: http://books.toscrape.com/
- Sandbox: http://toscrape.com/

## Legal and Ethical Considerations

Before scraping any website, consider:

1. Check the website's Terms of Service
2. Review the robots.txt file
3. Respect rate limits and server load
4. Use scraped data responsibly
5. Comply with local laws and regulations
6. Do not republish copyrighted content without permission

## Performance Optimization

### Caching Responses

```python
import requests_cache

session = requests_cache.CachedSession('demo_cache', expire_after=3600)
response = session.get(url)
```

### Parallel Processing

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=5) as executor:
    results = executor.map(scraper.fetch_page, urls)
```

### Database Storage

```python
import sqlite3

conn = sqlite3.connect('scraped_data.db')
df.to_sql('data', conn, if_exists='append', index=False)
```

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support and Questions

For issues, questions, or suggestions:

1. Check the Troubleshooting section
2. Review the examples
3. Check the official documentation
4. Contact the project maintainers

## License

This project is provided for educational purposes as part of the CodeAlpha internship program.

## Changelog

Version 1.0.0 (Initial Release)
- BeautifulSoup scraper
- Scrapy spider framework
- Advanced scraping with Selenium
- Data validation and processing
- Multiple export formats
- Comprehensive documentation

## Author

CodeAlpha Internship Program
Web Scraping Module
June 2026

## Acknowledgments

- CodeAlpha for the internship opportunity
- Open-source community for the libraries used
- Practice websites: quotes.toscrape.com, books.toscrape.com
