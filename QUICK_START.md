# Quick Start Guide - Web Scraping Project

Welcome to the CodeAlpha Web Scraping Project. This guide will get you up and running in minutes.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Chrome browser (for Selenium features)

## Installation (3 steps)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Create Output Directories

The script will automatically create these, but you can create them manually:

```bash
mkdir output data logs
```

### Step 3: Run the Application

```bash
python main.py
```

## Running Examples

### Quick Test: Scrape Quotes

```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper()
quotes = scraper.scrape_quotes()
scraper.save_to_csv(quotes, 'output/quotes.csv')
print(f"Scraped {len(quotes)} quotes!")
```

### Quick Test: Run All Examples

```bash
python examples.py
```

## Project Structure

```
CodeAlpha_webscraping/
├── main.py                  # Interactive menu (start here)
├── examples.py              # 7 practical examples
├── scraper_beautifulsoup.py # BeautifulSoup scraper
├── scraper_advanced.py      # Advanced techniques
├── scraper_scrapy.py        # Scrapy framework
├── utils.py                 # Utility functions
├── config.py                # Configuration
├── test_scraper.py          # Unit tests
├── requirements.txt         # Dependencies
├── README.md                # Full documentation
├── output/                  # Scraped data storage
├── data/                    # Raw data storage
└── logs/                    # Application logs
```

## Common Tasks

### 1. Scrape Quotes

```bash
python main.py
# Select option 1
```

Or programmatically:

```python
from scraper_beautifulsoup import BeautifulSoupScraper

scraper = BeautifulSoupScraper()
quotes = scraper.scrape_quotes()
scraper.save_to_csv(quotes, 'output/quotes.csv')
```

### 2. Scrape Books

```bash
python main.py
# Select option 2
```

### 3. Extract from Custom Website

```python
from scraper_advanced import AdvancedScraper

scraper = AdvancedScraper()
url = 'http://your-website.com'
soup = scraper.scrape_with_retry(url)

selectors = {
    'container': 'div.item',
    'title': 'h2',
    'price': 'span.price'
}

data = scraper.extract_structured_data(soup, selectors)
scraper.save_data(data, 'output/data.csv', 'csv')
```

### 4. Handle JavaScript Content

```python
from scraper_advanced import SeleniumScraper

scraper = SeleniumScraper(headless=True)
soup = scraper.scrape_dynamic_content('http://js-heavy-site.com')
# Process soup...
scraper.close()
```

### 5. Process and Validate Data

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
df.to_csv('output/clean_data.csv', index=False)
```

## Viewing Output

After scraping, check the output:

```bash
# View CSV files
cat output/quotes.csv

# View JSON files
cat output/quotes.json

# List all output files
ls output/
```

## Troubleshooting

### Connection Timeout

```python
# Increase timeout
response = requests.get(url, timeout=20)
```

### 403 Forbidden Error

```python
# Add proper headers
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Referer': 'https://www.google.com'
}
```

### JavaScript Not Rendering

Use Selenium instead of BeautifulSoup:

```python
from scraper_advanced import SeleniumScraper
scraper = SeleniumScraper()
```

### Chrome Driver Issues

```bash
pip install --upgrade webdriver-manager
```

## Running Tests

```bash
python test_scraper.py
```

## Next Steps

1. Read [README.md](README.md) for comprehensive documentation
2. Check [examples.py](examples.py) for 7 practical examples
3. Review [config.py](config.py) to customize settings
4. Modify selectors in [config.py](config.py) for your target websites

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Import errors | Make sure you ran `pip install -r requirements.txt` |
| Connection timeout | Increase timeout in config or use retry logic |
| JavaScript not rendering | Use SeleniumScraper instead of BeautifulSoup |
| Memory issues with large datasets | Process data in batches |
| Permission denied on files | Check file permissions and output directory |

## Key Features

- Multiple scraping approaches (BeautifulSoup, Scrapy, Selenium)
- Data validation and cleaning
- Multiple export formats (CSV, JSON, Excel)
- Retry logic with exponential backoff
- Rate limiting
- Comprehensive logging
- Configuration system
- Utility functions for data processing

## Support

For detailed information, see:
- Full documentation: [README.md](README.md)
- Examples: [examples.py](examples.py)
- Configuration: [config.py](config.py)
- Utilities: [utils.py](utils.py)

## Tips for Success

1. Always respect robots.txt and website policies
2. Add delays between requests (rate limiting)
3. Use proper User-Agent headers
4. Implement error handling for robustness
5. Test on small datasets first
6. Monitor logs for debugging
7. Save raw data before processing
8. Validate data after extraction

## Learning Resources

- BeautifulSoup: https://www.crummy.com/software/BeautifulSoup/
- Scrapy: https://scrapy.org/
- Selenium: https://selenium.dev/
- CSS Selectors: https://www.w3schools.com/cssref/
- XPath: https://www.w3schools.com/xml/xpath_intro.asp

## Sample Websites for Practice

- Quotes: http://quotes.toscrape.com/
- Books: http://books.toscrape.com/
- Sandbox: http://toscrape.com/

Happy scraping!
