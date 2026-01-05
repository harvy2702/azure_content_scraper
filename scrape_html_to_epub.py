"""
AZ-104 HTML to EPUB Direct Converter

This script scrapes Microsoft Learn content and converts it directly to EPUB
without the intermediate Markdown layer. This preserves more of the original
HTML formatting, styling, and structure.

EPUB files are essentially ZIP archives containing:
- XHTML content files
- CSS stylesheets
- Images
- Metadata (OPF) and navigation (NCX/NAV) files

Pandoc can convert HTML directly to EPUB, which is cleaner than HTML → MD → EPUB.
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import subprocess
import tempfile
import shutil
from urllib.parse import urljoin
import re

# Configuration
BASE_URL = "https://learn.microsoft.com"

# AZ-104 Learning Paths
LEARNING_PATHS = [
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/",
        "title": "Prerequisites for Azure Administrators",
        "index": 1
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-identities-governance/",
        "title": "Manage Identities and Governance in Azure",
        "index": 2
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-virtual-networks/",
        "title": "Configure and Manage Virtual Networks for Azure Administrators",
        "index": 3
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-storage/",
        "title": "Implement and Manage Storage in Azure",
        "index": 4
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-compute-resources/",
        "title": "Deploy and Manage Azure Compute Resources",
        "index": 5
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-monitor-backup-resources/",
        "title": "Monitor and Back Up Azure Resources",
        "index": 6
    }
]


def get_soup(url):
    """Fetches a URL and returns a BeautifulSoup object."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def clean_html_content(soup, page_url):
    """
    Extracts and cleans the main content from a unit page.
    Returns clean HTML string.
    """
    # Find main content area
    content_div = soup.find('div', class_='unit-content') or soup.find('main', id='main')
    
    if not content_div:
        return None
    
    # Make a copy to avoid modifying the original
    content = BeautifulSoup(str(content_div), 'html.parser')
    
    # Remove unwanted elements
    unwanted_selectors = [
        '.page-navigation', '.feedback-section', '.module-unit-selector',
        '.unit-page-header-container', '.unit-page-learning-path-wayfinding',
        '.assessment-header', '.xp-tag', '.duration-tag', '.azure-metadata',
        '.contributors', '.recommendation-content', '.next-section',
        '.rating-container', '.site-footer', '.mobile-nav', '.toc',
        '.popover-container', '.ms-author', '.metadata',
        '.display-flex.justify-content-between.align-items-center',
        '#unit-placeholders', '#right-rail', 'nav', 'header', 'footer',
        'script', 'style', 'noscript', 'iframe',
        '.visually-hidden', '.skip-to-main-link', '.cookie-banner',
        '.alert', '.banner', '.ad', '.advertisement'
    ]
    
    for selector in unwanted_selectors:
        for unwanted in content.select(selector):
            unwanted.decompose()
    
    # Remove buttons and unnecessary UI elements
    for div in content.find_all(['div', 'button', 'ul', 'span']):
        text = div.get_text(strip=True)
        if text in ["Add", "Add to plan", "Read in English", "Achievements", 
                    "Ask Learn", "Save", "Share", "Edit", "Copy"]:
            div.decompose()
    
    # Fix image URLs - convert relative to absolute
    for img in content.find_all('img'):
        if img.get('src'):
            abs_url = urljoin(page_url, img['src'])
            img['src'] = abs_url
            # Remove lazy loading attributes
            if img.get('data-src'):
                del img['data-src']
            if img.get('loading'):
                del img['loading']
    
    # Fix link URLs
    for a in content.find_all('a'):
        if a.get('href') and not a['href'].startswith(('http', '#', 'mailto:')):
            a['href'] = urljoin(page_url, a['href'])
    
    return str(content)


def get_module_units(module_url):
    """Gets all unit URLs from a module page."""
    soup = get_soup(module_url)
    if not soup:
        return None, []
    
    title = soup.find('h1').get_text(strip=True) if soup.find('h1') else "Unknown Module"
    
    unit_links = []
    unit_list = soup.find('ul', id='unit-list') or soup.find('div', class_='module-units')
    
    if unit_list:
        for a in unit_list.find_all('a', href=True):
            full_url = urljoin(module_url, a['href'])
            if full_url not in unit_links:
                unit_links.append(full_url)
    else:
        for a in soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(module_url, href)
            if full_url.startswith(module_url) and full_url != module_url:
                if full_url not in unit_links:
                    unit_links.append(full_url)
    
    return title, unit_links


def create_epub_from_html(lp_info, output_dir="epub"):
    """
    Scrapes a learning path and creates EPUB directly from HTML.
    """
    lp_url = lp_info['url']
    lp_title = lp_info['title']
    lp_index = lp_info['index']
    
    print(f"\n{'='*60}")
    print(f"[{lp_index}/6] {lp_title}")
    print(f"{'='*60}")
    print(f"URL: {lp_url}")
    
    # Fetch learning path page
    lp_soup = get_soup(lp_url)
    if not lp_soup:
        print(f"Failed to fetch learning path: {lp_url}")
        return False
    
    # Get all module URLs
    module_links = []
    for a in lp_soup.find_all('a', href=True):
        href = a['href']
        full_url = urljoin(lp_url, href)
        if '/training/modules/' in full_url:
            if '?' in full_url:
                full_url = full_url.split('?')[0]
            if full_url not in module_links:
                module_links.append(full_url)
    
    print(f"Found {len(module_links)} modules")
    
    # Create temporary directory for HTML files
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Build combined HTML document
        html_parts = []
        
        # HTML header with basic styling
        html_parts.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AZ-104: {lp_title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            color: #333;
        }}
        h1 {{ color: #0078d4; border-bottom: 2px solid #0078d4; padding-bottom: 10px; }}
        h2 {{ color: #106ebe; margin-top: 2em; }}
        h3 {{ color: #1a1a1a; }}
        code, pre {{
            background-color: #f4f4f4;
            border-radius: 4px;
            font-family: "Consolas", "Monaco", monospace;
        }}
        pre {{
            padding: 15px;
            overflow-x: auto;
            border: 1px solid #ddd;
        }}
        code {{ padding: 2px 6px; }}
        img {{
            max-width: 100%;
            height: auto;
            display: block;
            margin: 1em auto;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        th {{ background-color: #f4f4f4; }}
        blockquote {{
            border-left: 4px solid #0078d4;
            margin: 1em 0;
            padding-left: 1em;
            color: #555;
        }}
        .module-header {{
            background-color: #f0f6fc;
            padding: 15px;
            border-radius: 8px;
            margin: 2em 0 1em 0;
        }}
        .unit-header {{
            background-color: #fff8e6;
            padding: 10px 15px;
            border-left: 4px solid #ffc107;
            margin: 1.5em 0 1em 0;
        }}
        hr {{
            border: none;
            border-top: 1px solid #ddd;
            margin: 2em 0;
        }}
        a {{ color: #0078d4; }}
    </style>
</head>
<body>
''')
        
        # Title page
        html_parts.append(f'''
<h1>AZ-104: {lp_title}</h1>
<p><strong>Microsoft Azure Administrator Certification</strong></p>
<p>Source: <a href="{lp_url}">{lp_url}</a></p>
<hr>
''')
        
        # Process each module
        for mod_idx, module_url in enumerate(module_links, 1):
            print(f"  Module {mod_idx}/{len(module_links)}: {module_url.split('/')[-2]}")
            
            mod_title, unit_links = get_module_units(module_url)
            
            html_parts.append(f'''
<div class="module-header">
    <h2>Module {mod_idx}: {mod_title}</h2>
</div>
''')
            
            # Process each unit
            for unit_idx, unit_url in enumerate(unit_links, 1):
                print(f"    Unit {unit_idx}/{len(unit_links)}: {unit_url.split('/')[-1]}")
                
                unit_soup = get_soup(unit_url)
                if not unit_soup:
                    continue
                
                unit_title = unit_soup.find('h1').get_text(strip=True) if unit_soup.find('h1') else f"Unit {unit_idx}"
                
                html_parts.append(f'''
<div class="unit-header">
    <h3>Unit {unit_idx}: {unit_title}</h3>
</div>
''')
                
                # Get cleaned HTML content
                content_html = clean_html_content(unit_soup, unit_url)
                if content_html:
                    html_parts.append(content_html)
                
                html_parts.append('<hr>')
                time.sleep(0.3)
        
        # Close HTML
        html_parts.append('</body></html>')
        
        # Write combined HTML file
        html_file = os.path.join(temp_dir, 'content.html')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html_parts))
        
        print(f"\n  HTML file created: {os.path.getsize(html_file) / 1024:.1f} KB")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Convert HTML to EPUB using Pandoc
        epub_name = f"AZ-104 {lp_index:02d} {lp_title}.epub"
        epub_path = os.path.join(output_dir, epub_name)
        
        print(f"  Converting to EPUB...")
        
        cmd = [
            'pandoc',
            html_file,
            '-o', epub_path,
            '-f', 'html',  # Input format: HTML
            '-t', 'epub3',  # Output format: EPUB3
            '--metadata', f'title=AZ-104: {lp_title}',
            '--metadata', 'author=Microsoft Learn',
            '--metadata', 'lang=en',
            '--toc',
            '--toc-depth=3',
            '--epub-chapter-level=2',  # Split chapters at h2
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            size_mb = os.path.getsize(epub_path) / (1024 * 1024)
            print(f"  ✓ EPUB created: {epub_name} ({size_mb:.2f} MB)")
            return True
        else:
            print(f"  ✗ Error: {result.stderr}")
            return False
            
    finally:
        # Cleanup temp directory
        shutil.rmtree(temp_dir, ignore_errors=True)


def main():
    """Main function to process all learning paths."""
    print("=" * 60)
    print("AZ-104 HTML → EPUB Direct Converter")
    print("=" * 60)
    print("\nThis converter goes directly from HTML to EPUB,")
    print("preserving more formatting than the Markdown approach.\n")
    
    output_dir = "epub_html"
    
    success_count = 0
    for lp in LEARNING_PATHS:
        if create_epub_from_html(lp, output_dir):
            success_count += 1
    
    print("\n" + "=" * 60)
    print(f"COMPLETE: {success_count}/{len(LEARNING_PATHS)} EPUBs created")
    print(f"Output directory: {os.path.abspath(output_dir)}")
    print("=" * 60)
    
    # List generated files
    if os.path.exists(output_dir):
        print("\nGenerated files:")
        for f in sorted(os.listdir(output_dir)):
            if f.endswith('.epub'):
                size = os.path.getsize(os.path.join(output_dir, f)) / (1024 * 1024)
                print(f"  - {f} ({size:.2f} MB)")


if __name__ == "__main__":
    main()
