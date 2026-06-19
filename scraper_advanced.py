"""
Advanced Web Scraper Module
Demonstrates advanced scraping techniques including JavaScript rendering, data validation,
and error handling
"""

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
import logging
from datetime import datetime
from typing import List, Dict, Optional
import re

logger = logging.getLogger(__name__)


class DataValidator:
    """
    Validates and cleans scraped data
    """
    
    @staticmethod
    def clean_text(text: str) -> str:
        """Remove extra whitespace and special characters"""
        if not text:
            return text
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    @staticmethod
    def extract_numbers(text: str) -> Optional[float]:
        """Extract numeric values from text"""
        match = re.search(r'[\d.]+', text)
        return float(match.group()) if match else None
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def validate_url(url: str) -> bool:
        """Validate URL format"""
        pattern = r'^https?://.+'
        return bool(re.match(pattern, url))


class SeleniumScraper:
    """
    Scraper for JavaScript-rendered content using Selenium
    """
    
    def __init__(self, headless=True):
        """
        Initialize Selenium WebDriver
        
        Args:
            headless (bool): Run browser in headless mode
        """
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
        
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        self.wait = WebDriverWait(self.driver, 10)
    
    def scrape_dynamic_content(self, url: str, wait_selector: str = None) -> Optional[BeautifulSoup]:
        """
        Scrape JavaScript-rendered content
        
        Args:
            url (str): URL to scrape
            wait_selector (str): CSS selector to wait for
            
        Returns:
            BeautifulSoup object or None
        """
        try:
            self.driver.get(url)
            logger.info(f"Loaded page: {url}")
            
            if wait_selector:
                self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, wait_selector)))
                logger.info(f"Element loaded: {wait_selector}")
            
            # Wait for page to fully render
            time.sleep(2)
            
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            return soup
        except Exception as e:
            logger.error(f"Error scraping dynamic content from {url}: {e}")
            return None
    
    def scrape_with_scroll(self, url: str, max_scrolls: int = 5) -> Optional[BeautifulSoup]:
        """
        Scrape content with infinite scroll
        
        Args:
            url (str): URL to scrape
            max_scrolls (int): Maximum scroll iterations
            
        Returns:
            BeautifulSoup object or None
        """
        try:
            self.driver.get(url)
            logger.info(f"Loaded page: {url}")
            
            for scroll in range(max_scrolls):
                # Scroll to bottom
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                logger.info(f"Scroll {scroll + 1}/{max_scrolls} completed")
            
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            return soup
        except Exception as e:
            logger.error(f"Error scrolling on {url}: {e}")
            return None
    
    def scrape_with_interaction(self, url: str, actions: List[Dict]) -> Optional[BeautifulSoup]:
        """
        Scrape content after user interactions
        
        Args:
            url (str): URL to scrape
            actions (list): List of actions (click, fill, wait)
            
        Returns:
            BeautifulSoup object or None
        """
        try:
            self.driver.get(url)
            logger.info(f"Loaded page: {url}")
            
            for action in actions:
                action_type = action.get('type')
                selector = action.get('selector')
                value = action.get('value')
                
                if action_type == 'click':
                    element = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                    element.click()
                    logger.info(f"Clicked: {selector}")
                
                elif action_type == 'fill':
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    element.send_keys(value)
                    logger.info(f"Filled: {selector}")
                
                elif action_type == 'wait':
                    self.wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, selector)))
                    logger.info(f"Waited for: {selector}")
                
                time.sleep(1)
            
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            return soup
        except Exception as e:
            logger.error(f"Error during interaction: {e}")
            return None
    
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            logger.info("WebDriver closed")


class AdvancedScraper:
    """
    Advanced scraper with data processing capabilities
    """
    
    def __init__(self):
        self.validator = DataValidator()
    
    def scrape_with_retry(self, url: str, max_retries: int = 3) -> Optional[BeautifulSoup]:
        """
        Scrape with retry logic
        
        Args:
            url (str): URL to scrape
            max_retries (int): Maximum retry attempts
            
        Returns:
            BeautifulSoup object or None
        """
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        for attempt in range(max_retries):
            try:
                response = requests.get(url, headers=headers, timeout=10)
                response.raise_for_status()
                logger.info(f"Successfully fetched {url} on attempt {attempt + 1}")
                return BeautifulSoup(response.content, 'html.parser')
            except requests.RequestException as e:
                logger.warning(f"Attempt {attempt + 1} failed: {e}")
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
        
        logger.error(f"Failed to fetch {url} after {max_retries} attempts")
        return None
    
    def extract_structured_data(self, soup: BeautifulSoup, selectors: Dict) -> List[Dict]:
        """
        Extract structured data using CSS selectors
        
        Args:
            soup (BeautifulSoup): Parsed HTML
            selectors (dict): Dictionary of {key: selector} pairs
            
        Returns:
            List of dictionaries with extracted data
        """
        data = []
        container_selector = selectors.get('container')
        
        if not container_selector:
            return data
        
        containers = soup.select(container_selector)
        logger.info(f"Found {len(containers)} containers")
        
        for container in containers:
            item = {}
            for key, selector in selectors.items():
                if key != 'container':
                    element = container.select_one(selector)
                    item[key] = element.get_text(strip=True) if element else None
            
            item['scraped_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            data.append(item)
        
        return data
    
    def process_and_validate(self, data: List[Dict], validation_rules: Dict = None) -> pd.DataFrame:
        """
        Process and validate scraped data
        
        Args:
            data (list): Raw scraped data
            validation_rules (dict): Validation rules per field
            
        Returns:
            pandas DataFrame with cleaned data
        """
        df = pd.DataFrame(data)
        
        if validation_rules:
            for field, rule in validation_rules.items():
                if field in df.columns:
                    if rule == 'clean_text':
                        df[field] = df[field].apply(self.validator.clean_text)
                    elif rule == 'extract_numbers':
                        df[field] = df[field].apply(self.validator.extract_numbers)
        
        # Remove duplicates
        df = df.drop_duplicates()
        
        # Remove rows with all NaN values
        df = df.dropna(how='all')
        
        logger.info(f"Processed data: {len(df)} records")
        return df
    
    def save_data(self, data: List[Dict], filename: str, format: str = 'csv'):
        """
        Save data in multiple formats
        
        Args:
            data (list): Data to save
            filename (str): Output filename
            format (str): Output format (csv, json, excel)
        """
        try:
            df = pd.DataFrame(data)
            
            if format == 'csv':
                df.to_csv(filename, index=False, encoding='utf-8')
            elif format == 'json':
                df.to_json(filename, orient='records', indent=2)
            elif format == 'excel':
                df.to_excel(filename, index=False, engine='openpyxl')
            
            logger.info(f"Data saved to {filename} as {format}")
        except Exception as e:
            logger.error(f"Error saving data: {e}")


def main():
    """
    Main execution function
    """
    print("Advanced Web Scraper Example")
    
    # Example 1: Simple retry scraping
    scraper = AdvancedScraper()
    soup = scraper.scrape_with_retry('http://quotes.toscrape.com/')
    
    if soup:
        # Example selectors
        selectors = {
            'container': 'div.quote',
            'quote': 'span.text',
            'author': 'small.author',
            'tags': 'div.tags'
        }
        
        # Extract data
        data = scraper.extract_structured_data(soup, selectors)
        print(f"Extracted {len(data)} quotes")
        
        # Process and validate
        validation_rules = {
            'quote': 'clean_text',
            'author': 'clean_text'
        }
        
        df = scraper.process_and_validate(data, validation_rules)
        print(df.head())


if __name__ == '__main__':
    main()
