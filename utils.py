"""
Utility functions for web scraping project
Provides helper functions for data processing and web scraping
"""

import json
import csv
import time
from pathlib import Path
from typing import List, Dict, Any, Optional
import logging
from urllib.parse import urljoin, urlparse
import hashlib

logger = logging.getLogger(__name__)


class URLManager:
    """
    Manages URLs and handles URL-related operations
    """
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Check if URL is valid"""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except:
            return False
    
    @staticmethod
    def normalize_url(url: str) -> str:
        """Normalize URL format"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        return url
    
    @staticmethod
    def get_domain(url: str) -> str:
        """Extract domain from URL"""
        parsed = urlparse(url)
        return parsed.netloc
    
    @staticmethod
    def build_url(base_url: str, relative_url: str) -> str:
        """Build absolute URL from base and relative URLs"""
        return urljoin(base_url, relative_url)


class FileManager:
    """
    Manages file operations for scraped data
    """
    
    def __init__(self, output_dir: str = 'output'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def save_json(self, data: List[Dict], filename: str) -> bool:
        """Save data as JSON"""
        try:
            filepath = self.output_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved JSON: {filepath}")
            return True
        except Exception as e:
            logger.error(f"Error saving JSON: {e}")
            return False
    
    def save_csv(self, data: List[Dict], filename: str) -> bool:
        """Save data as CSV"""
        try:
            if not data:
                logger.warning("No data to save")
                return False
            
            filepath = self.output_dir / filename
            keys = data[0].keys()
            
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)
            
            logger.info(f"Saved CSV: {filepath}")
            return True
        except Exception as e:
            logger.error(f"Error saving CSV: {e}")
            return False
    
    def load_json(self, filename: str) -> Optional[List[Dict]]:
        """Load JSON data"""
        try:
            filepath = self.output_dir / filename
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading JSON: {e}")
            return None
    
    def load_csv(self, filename: str) -> Optional[List[Dict]]:
        """Load CSV data"""
        try:
            filepath = self.output_dir / filename
            data = []
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                data = list(reader)
            return data
        except Exception as e:
            logger.error(f"Error loading CSV: {e}")
            return None
    
    def list_files(self) -> List[str]:
        """List all files in output directory"""
        return [f.name for f in self.output_dir.iterdir() if f.is_file()]


class DataProcessor:
    """
    Process and transform scraped data
    """
    
    @staticmethod
    def remove_duplicates(data: List[Dict], key: str = None) -> List[Dict]:
        """Remove duplicate records"""
        if not key:
            # Remove complete duplicates
            seen = set()
            unique = []
            for item in data:
                item_hash = hashlib.md5(
                    json.dumps(item, sort_keys=True, default=str).encode()
                ).hexdigest()
                if item_hash not in seen:
                    seen.add(item_hash)
                    unique.append(item)
            return unique
        else:
            # Remove duplicates by key
            seen = set()
            unique = []
            for item in data:
                if item.get(key) not in seen:
                    seen.add(item.get(key))
                    unique.append(item)
            return unique
    
    @staticmethod
    def filter_data(data: List[Dict], criteria: Dict) -> List[Dict]:
        """Filter data based on criteria"""
        filtered = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if match:
                filtered.append(item)
        return filtered
    
    @staticmethod
    def merge_datasets(datasets: List[List[Dict]]) -> List[Dict]:
        """Merge multiple datasets"""
        merged = []
        for dataset in datasets:
            merged.extend(dataset)
        return merged
    
    @staticmethod
    def add_metadata(data: List[Dict], metadata: Dict) -> List[Dict]:
        """Add metadata to all records"""
        for item in data:
            item.update(metadata)
        return data
    
    @staticmethod
    def extract_fields(data: List[Dict], fields: List[str]) -> List[Dict]:
        """Extract specific fields from data"""
        extracted = []
        for item in data:
            extracted_item = {field: item.get(field) for field in fields}
            extracted.append(extracted_item)
        return extracted
    
    @staticmethod
    def sort_data(data: List[Dict], key: str, reverse: bool = False) -> List[Dict]:
        """Sort data by key"""
        return sorted(data, key=lambda x: x.get(key, ''), reverse=reverse)
    
    @staticmethod
    def group_by(data: List[Dict], key: str) -> Dict[Any, List[Dict]]:
        """Group data by key"""
        grouped = {}
        for item in data:
            group_key = item.get(key)
            if group_key not in grouped:
                grouped[group_key] = []
            grouped[group_key].append(item)
        return grouped


class RateLimiter:
    """
    Rate limiting for API/web requests
    """
    
    def __init__(self, requests_per_second: float = 1.0):
        self.delay = 1.0 / requests_per_second
        self.last_request_time = 0
    
    def wait(self):
        """Wait if necessary to maintain rate limit"""
        current_time = time.time()
        time_since_last_request = current_time - self.last_request_time
        
        if time_since_last_request < self.delay:
            sleep_time = self.delay - time_since_last_request
            time.sleep(sleep_time)
            logger.debug(f"Rate limited: waited {sleep_time:.2f}s")
        
        self.last_request_time = time.time()


class RetryStrategy:
    """
    Retry strategies for failed requests
    """
    
    @staticmethod
    def exponential_backoff(attempt: int, base_delay: float = 1.0) -> float:
        """Calculate exponential backoff delay"""
        return base_delay * (2 ** attempt)
    
    @staticmethod
    def linear_backoff(attempt: int, increment: float = 1.0) -> float:
        """Calculate linear backoff delay"""
        return increment * (attempt + 1)
    
    @staticmethod
    def fibonacci_backoff(attempt: int) -> float:
        """Calculate Fibonacci backoff delay"""
        a, b = 1, 1
        for _ in range(attempt):
            a, b = b, a + b
        return float(a)


class Logger:
    """
    Custom logger configuration
    """
    
    @staticmethod
    def setup_logger(name: str, log_file: str = None, level=logging.INFO) -> logging.Logger:
        """Setup logger with file and console handlers"""
        logger = logging.getLogger(name)
        logger.setLevel(level)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        console_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        console_handler.setFormatter(console_format)
        logger.addHandler(console_handler)
        
        # File handler
        if log_file:
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(level)
            file_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            file_handler.setFormatter(file_format)
            logger.addHandler(file_handler)
        
        return logger


class Statistics:
    """
    Calculate statistics from scraped data
    """
    
    @staticmethod
    def count_by_field(data: List[Dict], field: str) -> Dict[Any, int]:
        """Count occurrences of values in a field"""
        counts = {}
        for item in data:
            value = item.get(field)
            counts[value] = counts.get(value, 0) + 1
        return counts
    
    @staticmethod
    def get_summary(data: List[Dict]) -> Dict[str, Any]:
        """Get summary statistics"""
        return {
            'total_records': len(data),
            'unique_keys': len(set().union(*[set(item.keys()) for item in data])),
            'fields': list(data[0].keys()) if data else [],
            'sample_record': data[0] if data else None
        }
    
    @staticmethod
    def get_field_stats(data: List[Dict], field: str) -> Dict[str, Any]:
        """Get statistics for a specific field"""
        values = [item.get(field) for item in data if item.get(field)]
        
        stats = {
            'count': len(values),
            'unique': len(set(values)),
            'null': len(data) - len(values)
        }
        
        # Try to calculate numeric stats
        try:
            numeric_values = [float(v) for v in values if v]
            if numeric_values:
                stats['min'] = min(numeric_values)
                stats['max'] = max(numeric_values)
                stats['avg'] = sum(numeric_values) / len(numeric_values)
        except (ValueError, TypeError):
            pass
        
        return stats


# Example usage
if __name__ == '__main__':
    # Setup logger
    logger = Logger.setup_logger('utils_demo', 'utils.log')
    
    # Example data
    sample_data = [
        {'name': 'Item 1', 'price': 100, 'category': 'A'},
        {'name': 'Item 2', 'price': 200, 'category': 'B'},
        {'name': 'Item 3', 'price': 150, 'category': 'A'},
        {'name': 'Item 1', 'price': 100, 'category': 'A'},  # Duplicate
    ]
    
    # Test data processor
    processor = DataProcessor()
    
    # Remove duplicates
    unique_data = processor.remove_duplicates(sample_data)
    print(f"Original: {len(sample_data)}, Unique: {len(unique_data)}")
    
    # Group by category
    grouped = processor.group_by(unique_data, 'category')
    print(f"Grouped by category: {grouped}")
    
    # Get statistics
    stats = Statistics.get_summary(unique_data)
    print(f"Summary: {stats}")
    
    # File management
    file_manager = FileManager()
    file_manager.save_json(unique_data, 'sample_data.json')
    loaded_data = file_manager.load_json('sample_data.json')
    print(f"Saved and loaded: {len(loaded_data)} records")
