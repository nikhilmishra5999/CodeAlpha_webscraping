"""
Unit tests for Web Scraping Project
Tests core functionality of scraping modules
"""

import unittest
import tempfile
import json
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

from utils import (
    URLManager, FileManager, DataProcessor, 
    RateLimiter, DataValidator, Statistics
)
from config import get_config, get_website_config


class TestURLManager(unittest.TestCase):
    """Test URLManager functionality"""
    
    def setUp(self):
        self.manager = URLManager()
    
    def test_valid_url(self):
        """Test URL validation"""
        self.assertTrue(self.manager.is_valid_url('http://example.com'))
        self.assertTrue(self.manager.is_valid_url('https://example.com/path'))
        self.assertFalse(self.manager.is_valid_url('invalid-url'))
        self.assertFalse(self.manager.is_valid_url(''))
    
    def test_normalize_url(self):
        """Test URL normalization"""
        url = self.manager.normalize_url('example.com')
        self.assertTrue(url.startswith('https://'))
        
        url = self.manager.normalize_url('http://example.com')
        self.assertTrue(url.startswith('http://'))
    
    def test_get_domain(self):
        """Test domain extraction"""
        domain = self.manager.get_domain('http://example.com/path')
        self.assertEqual(domain, 'example.com')
    
    def test_build_url(self):
        """Test URL building"""
        base = 'http://example.com/path/'
        relative = 'page.html'
        result = self.manager.build_url(base, relative)
        self.assertIn('page.html', result)


class TestFileManager(unittest.TestCase):
    """Test FileManager functionality"""
    
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.manager = FileManager(self.temp_dir)
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)
    
    def test_save_and_load_json(self):
        """Test JSON save/load"""
        data = [{'id': 1, 'name': 'Test'}]
        self.manager.save_json(data, 'test.json')
        loaded = self.manager.load_json('test.json')
        self.assertEqual(data, loaded)
    
    def test_save_and_load_csv(self):
        """Test CSV save/load"""
        data = [{'id': 1, 'name': 'Test'}, {'id': 2, 'name': 'Test2'}]
        self.manager.save_csv(data, 'test.csv')
        loaded = self.manager.load_csv('test.csv')
        self.assertEqual(len(loaded), len(data))
    
    def test_list_files(self):
        """Test file listing"""
        data = [{'id': 1}]
        self.manager.save_json(data, 'test1.json')
        self.manager.save_json(data, 'test2.json')
        files = self.manager.list_files()
        self.assertGreaterEqual(len(files), 2)


class TestDataProcessor(unittest.TestCase):
    """Test DataProcessor functionality"""
    
    def setUp(self):
        self.processor = DataProcessor()
        self.sample_data = [
            {'id': 1, 'name': 'Item1', 'price': 100},
            {'id': 2, 'name': 'Item2', 'price': 200},
            {'id': 1, 'name': 'Item1', 'price': 100},  # Duplicate
        ]
    
    def test_remove_duplicates(self):
        """Test duplicate removal"""
        unique = self.processor.remove_duplicates(self.sample_data)
        self.assertEqual(len(unique), 2)
    
    def test_filter_data(self):
        """Test data filtering"""
        filtered = self.processor.filter_data(self.sample_data, {'id': 1})
        self.assertEqual(len(filtered), 2)  # One is duplicate
    
    def test_group_by(self):
        """Test grouping"""
        grouped = self.processor.group_by(self.sample_data, 'price')
        self.assertIn(100, grouped)
        self.assertIn(200, grouped)
    
    def test_sort_data(self):
        """Test sorting"""
        sorted_data = self.processor.sort_data(self.sample_data, 'price')
        self.assertEqual(sorted_data[0]['price'], 100)
    
    def test_extract_fields(self):
        """Test field extraction"""
        extracted = self.processor.extract_fields(self.sample_data, ['id', 'name'])
        self.assertIn('id', extracted[0])
        self.assertIn('name', extracted[0])
        self.assertNotIn('price', extracted[0])


class TestDataValidator(unittest.TestCase):
    """Test DataValidator functionality"""
    
    def setUp(self):
        self.validator = DataValidator()
    
    def test_clean_text(self):
        """Test text cleaning"""
        text = "  This   has   spaces  "
        clean = self.validator.clean_text(text)
        self.assertEqual(clean, "This has spaces")
    
    def test_validate_email(self):
        """Test email validation"""
        self.assertTrue(self.validator.validate_email('test@example.com'))
        self.assertFalse(self.validator.validate_email('invalid-email'))
    
    def test_validate_url(self):
        """Test URL validation"""
        self.assertTrue(self.validator.validate_url('http://example.com'))
        self.assertFalse(self.validator.validate_url('invalid-url'))


class TestStatistics(unittest.TestCase):
    """Test Statistics functionality"""
    
    def setUp(self):
        self.sample_data = [
            {'id': 1, 'category': 'A'},
            {'id': 2, 'category': 'B'},
            {'id': 3, 'category': 'A'},
        ]
    
    def test_count_by_field(self):
        """Test counting"""
        counts = Statistics.count_by_field(self.sample_data, 'category')
        self.assertEqual(counts['A'], 2)
        self.assertEqual(counts['B'], 1)
    
    def test_get_summary(self):
        """Test summary generation"""
        summary = Statistics.get_summary(self.sample_data)
        self.assertEqual(summary['total_records'], 3)
        self.assertIn('id', summary['fields'])


class TestRateLimiter(unittest.TestCase):
    """Test RateLimiter functionality"""
    
    def test_rate_limiting(self):
        """Test rate limiting"""
        import time
        limiter = RateLimiter(requests_per_second=10)
        
        start = time.time()
        for _ in range(5):
            limiter.wait()
        elapsed = time.time() - start
        
        # Should complete in less than 1 second for 10 requests/sec
        self.assertLess(elapsed, 1.0)


class TestConfiguration(unittest.TestCase):
    """Test configuration system"""
    
    def test_get_config(self):
        """Test config retrieval"""
        config = get_config('scraping')
        self.assertIn('timeout', config)
        self.assertIn('max_retries', config)
    
    def test_get_website_config(self):
        """Test website config"""
        quotes_config = get_website_config('quotes')
        self.assertIn('base_url', quotes_config)
        self.assertIn('selectors', quotes_config)


def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestURLManager))
    suite.addTests(loader.loadTestsFromTestCase(TestFileManager))
    suite.addTests(loader.loadTestsFromTestCase(TestDataProcessor))
    suite.addTests(loader.loadTestsFromTestCase(TestDataValidator))
    suite.addTests(loader.loadTestsFromTestCase(TestStatistics))
    suite.addTests(loader.loadTestsFromTestCase(TestRateLimiter))
    suite.addTests(loader.loadTestsFromTestCase(TestConfiguration))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result


if __name__ == '__main__':
    run_tests()
