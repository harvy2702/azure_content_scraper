"""
Test: HTML to EPUB with Context Information

This version adds module/unit numbering and context breadcrumbs
similar to the Markdown approach for better navigation.
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import subprocess
import tempfile
import shutil
from urllib.parse import urljoin

# Configuration
BASE_URL = "https://learn.microsoft.com"

def get_soup(url):
    """Fetches a URL and returns a BeautifulSoup object."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def clean_html_content(soup, page_url):
    """Extracts and cleans the main content from a unit page."""
    content_div = soup.find('div', class_='unit-content') or soup.find('main', id='main')
    
    if not content_div:
        return None
    
    content = BeautifulSoup(str(content_div), 'html.parser')
    
    # Remove unwanted elements
    unwanted_selectors = [
        '.page-navigation', '.feedback-section', '.module-unit-selector',
        '.unit-page-header-container', '.unit-page-learning-path-wayfinding',
        '.assessment-header', '.xp-tag', '.duration-tag', '.azure-metadata',
        '.contributors', '.recommendation-content', '.next-section',
        '.rating-container', '.site-footer', '.mobile-nav', '.toc',
        '.popover-container', '.ms-author', '.metadata',
        '#unit-placeholders', '#right-rail', 'nav', 'header', 'footer',
        'script', 'style', 'noscript', 'iframe',
        '.visually-hidden', '.skip-to-main-link'
    ]
    
    for selector in unwanted_selectors:
        for unwanted in content.select(selector):
            unwanted.decompose()
    
    # Remove buttons and UI elements
    for div in content.find_all(['div', 'button', 'ul', 'span']):
        text = div.get_text(strip=True)
        if text in ["Add", "Add to plan", "Read in English", "Achievements", "Ask Learn"]:
            div.decompose()
    
    # Fix image URLs
    for img in content.find_all('img'):
        if img.get('src'):
            img['src'] = urljoin(page_url, img['src'])
            if img.get('data-src'):
                del img['data-src']
    
    # Fix link URLs
    for a in content.find_all('a'):
        if a.get('href') and not a['href'].startswith(('http', '#', 'mailto:')):
            a['href'] = urljoin(page_url, a['href'])
    
    return str(content)


def get_module_units(module_url):
    """Gets all unit URLs and titles from a module page."""
    soup = get_soup(module_url)
    if not soup:
        return None, []
    
    title = soup.find('h1').get_text(strip=True) if soup.find('h1') else "Unknown Module"
    
    unit_links = []
    unit_list = soup.find('ul', id='unit-list') or soup.find('div', class_='module-units')
    
    if unit_list:
        for a in unit_list.find_all('a', href=True):
            full_url = urljoin(module_url, a['href'])
            unit_title = a.get_text(strip=True)
            if full_url not in [u['url'] for u in unit_links]:
                unit_links.append({'url': full_url, 'title': unit_title})
    
    return title, unit_links


def create_sample_html_with_context():
    """
    Creates a sample HTML showing the improved structure with context.
    Only processes the first learning path for demonstration.
    """
    
    lp_url = "https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/"
    lp_title = "Prerequisites for Azure Administrators"
    
    print("=" * 60)
    print("Sample: HTML with Context Information")
    print("=" * 60)
    print(f"\nProcessing: {lp_title}")
    print(f"URL: {lp_url}\n")
    
    # Fetch learning path page
    lp_soup = get_soup(lp_url)
    if not lp_soup:
        return
    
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
    
    total_modules = len(module_links)
    print(f"Found {total_modules} modules\n")
    
    # Create temp directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        html_parts = []
        
        # HTML header with styling
        html_parts.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AZ-104: {lp_title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
            line-height: 1.6;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            color: #333;
        }}
        h1 {{ color: #0078d4; border-bottom: 2px solid #0078d4; padding-bottom: 10px; }}
        h2 {{ 
            color: #106ebe; 
            margin-top: 2em;
            background-color: #f0f6fc;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #0078d4;
        }}
        h3 {{ 
            color: #1a1a1a;
            background-color: #fff8e6;
            padding: 10px 15px;
            border-left: 4px solid #ffc107;
            margin-top: 1.5em;
        }}
        .context {{
            background-color: #f5f5f5;
            border-left: 4px solid #6c757d;
            padding: 10px 15px;
            margin: 1em 0;
            font-style: italic;
            color: #555;
        }}
        .context strong {{
            color: #333;
        }}
        code, pre {{
            background-color: #f4f4f4;
            border-radius: 4px;
            font-family: "Consolas", "Monaco", monospace;
        }}
        pre {{ padding: 15px; overflow-x: auto; border: 1px solid #ddd; }}
        img {{ max-width: 100%; height: auto; display: block; margin: 1em auto; }}
        table {{ border-collapse: collapse; width: 100%; margin: 1em 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f4f4f4; }}
        hr {{ border: none; border-top: 1px solid #ddd; margin: 2em 0; }}
        a {{ color: #0078d4; }}
    </style>
</head>
<body>
''')
        
        # Title page
        html_parts.append(f'''
<h1>Learning Path: AZ-104: {lp_title}</h1>
<p><strong>Source:</strong> <a href="{lp_url}">{lp_url}</a></p>
<hr>
''')
        
        # Process only first module for demo (limit units to 2 for speed)
        for mod_idx, module_url in enumerate(module_links[:1], 1):  # Only 1st module
            print(f"  Module {mod_idx}/{total_modules}: {module_url.split('/')[-2]}")
            
            mod_title, units = get_module_units(module_url)
            total_units = len(units)
            
            # MODULE HEADER with numbering
            module_header = f"Module ({mod_idx}/{total_modules}): {mod_title}"
            html_parts.append(f'''
<h2>{module_header}</h2>
''')
            
            # Process only first 2 units for demo
            for unit_idx, unit_info in enumerate(units[:2], 1):
                unit_url = unit_info['url']
                print(f"    Unit {unit_idx}/{total_units}: {unit_url.split('/')[-1]}")
                
                unit_soup = get_soup(unit_url)
                if not unit_soup:
                    continue
                
                unit_title = unit_soup.find('h1').get_text(strip=True) if unit_soup.find('h1') else f"Unit {unit_idx}"
                
                # CONTEXT BREADCRUMB (like the MD version)
                html_parts.append(f'''
<div class="context">
    <strong>Context:</strong> {module_header}
</div>
''')
                
                # UNIT HEADER with numbering
                unit_header = f"Unit ({unit_idx}/{total_units}): {unit_title}"
                html_parts.append(f'''
<h3>{unit_header}</h3>
''')
                
                # Get cleaned content
                content_html = clean_html_content(unit_soup, unit_url)
                if content_html:
                    html_parts.append(content_html)
                
                html_parts.append('<hr>')
                time.sleep(0.3)
        
        html_parts.append('</body></html>')
        
        # Write HTML file
        html_file = os.path.join(temp_dir, 'sample_content.html')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html_parts))
        
        # Also save a copy in workspace for review
        sample_output = 'sample_html_with_context.html'
        with open(sample_output, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html_parts))
        
        print(f"\n✓ Sample HTML saved: {sample_output}")
        print(f"  File size: {os.path.getsize(sample_output) / 1024:.1f} KB")
        
        # Convert to EPUB
        os.makedirs('epub_html_v2', exist_ok=True)
        epub_path = 'epub_html_v2/SAMPLE_AZ-104_with_context.epub'
        
        cmd = [
            'pandoc', html_file,
            '-o', epub_path,
            '-f', 'html',
            '-t', 'epub3',
            '--metadata', f'title=SAMPLE: AZ-104 with Context',
            '--metadata', 'author=Microsoft Learn',
            '--toc', '--toc-depth=3',
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✓ Sample EPUB saved: {epub_path}")
            print(f"  File size: {os.path.getsize(epub_path) / 1024:.1f} KB")
        else:
            print(f"✗ EPUB Error: {result.stderr}")
        
        # Show sample of the HTML structure
        print("\n" + "=" * 60)
        print("SAMPLE HTML STRUCTURE (first 100 lines):")
        print("=" * 60)
        with open(sample_output, 'r') as f:
            lines = f.readlines()
            for i, line in enumerate(lines[:100], 1):
                print(f"{i:3}: {line.rstrip()}")
        
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    create_sample_html_with_context()
