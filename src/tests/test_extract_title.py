import unittest

from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        md = """
# H1 Title
"""

        title = extract_title(md)
        self.assertEqual(title, "H1 Title")
    