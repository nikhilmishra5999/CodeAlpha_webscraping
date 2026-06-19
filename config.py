"""
Configuration file for Web Scraping Project
Contains settings and constants for the scraping operations
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent

# Output directories
OUTPUT_DIR = PROJECT_ROOT / 'output'
DATA_DIR = PROJECT_ROOT / 'data'
LOGS_DIR = PROJECT_ROOT / 'logs'

# Create directories if they don't exist
OUTPUT_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Scraping settings
SCRAPING_CONFIG = {
    # Request settings
    'timeout': 10,
    'max_retries': 3,
    'retry_delay': 2,
    
    # Rate limiting
    'requests_per_second': 1.0,
    'delay_between_requests': 1,
    
    # Headers
    'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'headers': {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1'
    },
    
    # Pagination
    'max_pages': 5,
    'page_param': 'page',
    
    # Selenium settings
    'headless': True,
    'page_load_timeout': 15,
    'implicit_wait': 10,
    'explicit_wait': 10,
}

# Logging configuration
LOGGING_CONFIG = {
    'log_file': str(LOGS_DIR / 'scraping.log'),
    'log_level': 'INFO',
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'date_format': '%Y-%m-%d %H:%M:%S',
}

# Target websites configuration
WEBSITES = {
    'quotes': {
        'base_url': 'http://quotes.toscrape.com/',
        'name': 'Quotes Website',
        'description': 'Famous quotes collection',
        'selectors': {
            'container': 'div.quote',
            'quote': 'span.text',
            'author': 'small.author',
            'tags': 'div.tags a.tag'
        },
        'pagination': True,
        'javascript_required': False
    },
    'books': {
        'base_url': 'http://books.toscrape.com/',
        'name': 'Books Website',
        'description': 'Online bookstore',
        'selectors': {
            'container': 'article.product_pod',
            'title': 'h3 a',
            'price': 'p.price_color',
            'availability': 'p.instock.availability',
            'rating': 'p.star-rating'
        },
        'pagination': True,
        'javascript_required': False
    }
}

# Data validation rules
VALIDATION_RULES = {
    'default': {
        'quote': 'clean_text',
        'author': 'clean_text',
        'title': 'clean_text',
        'email': 'validate_email',
        'url': 'validate_url'
    }
}

# Export settings
EXPORT_CONFIG = {
    'csv': {
        'encoding': 'utf-8',
        'quoting': 'minimal'
    },
    'json': {
        'indent': 2,
        'ensure_ascii': False
    },
    'excel': {
        'engine': 'openpyxl'
    }
}

# API endpoints (if needed for future extensions)
API_ENDPOINTS = {
    'example': 'https://api.example.com/data'
}

# Proxy settings (if needed)
PROXY_CONFIG = {
    'use_proxy': False,
    'proxy_list': [],
    'rotate_proxy': False
}

# Advanced settings
ADVANCED_CONFIG = {
    'cache_responses': False,
    'cache_expire_hours': 24,
    'parallel_requests': False,
    'max_workers': 5,
    'memory_limit_mb': 1024,
}

# Error handling
ERROR_HANDLING = {
    'on_error': 'continue',  # 'continue', 'retry', 'stop'
    'log_errors': True,
    'save_failed_urls': True,
}

# Feature flags
FEATURES = {
    'enable_beautifulsoup': True,
    'enable_scrapy': True,
    'enable_selenium': True,
    'enable_validation': True,
    'enable_caching': False,
}


def get_config(section: str = None):
    """
    Get configuration section
    
    Args:
        section (str): Configuration section name
        
    Returns:
        Configuration dictionary or value
    """
    config = {
        'scraping': SCRAPING_CONFIG,
        'logging': LOGGING_CONFIG,
        'websites': WEBSITES,
        'validation': VALIDATION_RULES,
        'export': EXPORT_CONFIG,
        'api': API_ENDPOINTS,
        'proxy': PROXY_CONFIG,
        'advanced': ADVANCED_CONFIG,
        'error_handling': ERROR_HANDLING,
        'features': FEATURES,
    }
    
    if section:
        return config.get(section)
    return config


def get_website_config(website: str):
    """Get configuration for specific website"""
    return WEBSITES.get(website)


def print_config():
    """Print all configuration settings"""
    import json
    config = get_config()
    print(json.dumps(config, indent=2, default=str))


if __name__ == '__main__':
    print("Configuration Settings:")
    print("=" * 60)
    print_config()
    print("=" * 60)
    print(f"Output Directory: {OUTPUT_DIR}")
    print(f"Data Directory: {DATA_DIR}")
    print(f"Logs Directory: {LOGS_DIR}")
