"""
Test the HTML to EPUB converter with just the first learning path.
"""

import sys
sys.path.insert(0, '.')

from scrape_html_to_epub import create_epub_from_html, LEARNING_PATHS

# Test with just the first learning path
print("Testing HTML → EPUB conversion with Learning Path 1...\n")
create_epub_from_html(LEARNING_PATHS[0], "epub_html")
