import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlparse

HTML = (Path(__file__).resolve().parents[1] / 'index.html').read_text(encoding='utf-8')
MATCH = re.search(r'const DATA = (\[.*?\]);\s*\nconst I18N', HTML, re.S)

class DirectoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not MATCH:
            raise AssertionError('DATA block not found')
        cls.data = json.loads(MATCH.group(1))

    def test_entries_have_unique_ids_and_descriptions(self):
        self.assertGreater(len(self.data), 0)
        ids = [item['id'] for item in self.data]
        self.assertEqual(len(ids), len(set(ids)))
        for item in self.data:
            with self.subTest(item=item.get('name')):
                self.assertTrue(item.get('name'))
                self.assertTrue(item.get('desc'))
                self.assertIn(urlparse(item['url']).scheme, ('https', 'http'))

    def test_only_ai_api_categories(self):
        self.assertEqual({x['cat'] for x in self.data}, {'مستندات رسمی', 'پرووایدرهای معرفی‌شده'})

    def test_optional_endpoints_are_https(self):
        for item in self.data:
            if item.get('base'):
                self.assertEqual(urlparse(item['base']).scheme, 'https')

if __name__ == '__main__':
    unittest.main()
