"""
Improved HTML to EPUB with Context Information (v2)

Better content extraction and cleaner HTML output.
"""

import requests
from bs4 import BeautifulSoup
import os
import time
import subprocess
import tempfile
import shutil
from urllib.parse import urljoin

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
    """
    Extracts and cleans the main content from a unit page.
    Returns clean HTML string with only the essential content.
    """
    # Try to find the most specific content container
    content_div = (
        soup.find('div', id='module-unit-content') or
        soup.find('div', class_='unit-content') or 
        soup.find('div', class_='content') or
        soup.find('main', id='main')
    )
    
    if not content_div:
        return None
    
    content = BeautifulSoup(str(content_div), 'html.parser')
    
    # Remove unwanted elements - comprehensive list
    unwanted_selectors = [
        # Navigation and headers
        '.page-navigation', '.feedback-section', '.module-unit-selector',
        '.unit-page-header-container', '.unit-page-learning-path-wayfinding',
        '#article-header', '#article-header-breadcrumbs', 'bread-crumbs',
        '.breadcrumbs', '.popover', 'details',
        
        # UI elements
        '.assessment-header', '.xp-tag', '.duration-tag', '.azure-metadata',
        '.contributors', '.recommendation-content', '.next-section',
        '.rating-container', '.site-footer', '.mobile-nav', '.toc',
        '.popover-container', '.ms-author', '.metadata',
        '#unit-placeholders', '#right-rail',
        '#module-unit-module-assessment-message-container',
        '#module-unit-notification-container',
        
        # Standard HTML elements to remove
        'nav', 'header', 'footer', 'script', 'style', 'noscript', 'iframe',
        '.visually-hidden', '.skip-to-main-link',
        
        # Microsoft-specific classes
        '.display-none-print', '.opacity-none',
        '[hidden]', '[aria-hidden="true"]',
    ]
    
    for selector in unwanted_selectors:
        for unwanted in content.select(selector):
            unwanted.decompose()
    
    # Remove buttons and UI elements by text
    remove_texts = ["Add", "Add to plan", "Read in English", "Achievements", 
                    "Ask Learn", "Save", "Share", "Edit", "Copy", "More actions"]
    for div in content.find_all(['div', 'button', 'ul', 'span', 'a', 'summary']):
        text = div.get_text(strip=True)
        if text in remove_texts:
            div.decompose()
    
    # Remove empty divs and containers
    for div in content.find_all(['div', 'span']):
        if not div.get_text(strip=True) and not div.find(['img', 'table', 'pre', 'code']):
            div.decompose()
    
    # Fix image URLs - convert relative to absolute
    for img in content.find_all('img'):
        if img.get('src'):
            img['src'] = urljoin(page_url, img['src'])
            # Remove lazy loading and other attributes
            for attr in ['data-src', 'loading', 'data-bi-name', 'data-linktype']:
                if img.get(attr):
                    del img[attr]
    
    # Fix link URLs
    for a in content.find_all('a'):
        if a.get('href') and not a['href'].startswith(('http', '#', 'mailto:')):
            a['href'] = urljoin(page_url, a['href'])
        # Remove tracking attributes
        for attr in ['data-bi-name', 'data-linktype', 'data-check-hidden']:
            if a.get(attr):
                del a[attr]
    
    # Remove unnecessary wrapper divs, keeping content
    # This simplifies the HTML structure
    result_html = str(content)
    
    return result_html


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
    """
    
    lp_url = "https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/"
    lp_title = "Prerequisites for Azure Administrators"
    
    print("=" * 60)
    print("Sample: Improved HTML with Context (v2)")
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
    
    html_parts = []
    
    # HTML header with styling optimized for e-readers
    html_parts.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AZ-104: {lp_title}</title>
    <style>
        body {{
            font-family: Georgia, "Times New Roman", serif;
            line-height: 1.7;
            max-width: 100%;
            margin: 0;
            padding: 1em;
            color: #222;
        }}
        h1 {{ 
            color: #0066cc; 
            border-bottom: 3px solid #0066cc; 
            padding-bottom: 0.5em;
            font-size: 1.8em;
        }}
        h2 {{ 
            color: #004080;
            background-color: #e6f2ff;
            padding: 0.8em;
            border-left: 5px solid #0066cc;
            margin-top: 2em;
            font-size: 1.4em;
            page-break-before: always;
        }}
        h3 {{ 
            color: #333;
            background-color: #fff9e6;
            padding: 0.6em 0.8em;
            border-left: 5px solid #ffcc00;
            margin-top: 1.5em;
            font-size: 1.2em;
        }}
        .context {{
            background-color: #f0f0f0;
            border-left: 4px solid #888;
            padding: 0.8em 1em;
            margin: 1em 0;
            font-style: italic;
            color: #555;
            font-size: 0.9em;
        }}
        .context strong {{
            color: #333;
            font-style: normal;
        }}
        code {{
            background-color: #f5f5f5;
            padding: 0.2em 0.4em;
            border-radius: 3px;
            font-family: "Courier New", monospace;
            font-size: 0.9em;
        }}
        pre {{
            background-color: #f5f5f5;
            padding: 1em;
            overflow-x: auto;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-size: 0.85em;
        }}
        pre code {{
            background: none;
            padding: 0;
        }}
        img {{
            max-width: 100%;
            height: auto;
            display: block;
            margin: 1.5em auto;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1.5em 0;
            font-size: 0.9em;
        }}
        th, td {{
            border: 1px solid #ccc;
            padding: 0.6em;
            text-align: left;
        }}
        th {{
            background-color: #e6e6e6;
            font-weight: bold;
        }}
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        blockquote {{
            border-left: 4px solid #0066cc;
            margin: 1em 0;
            padding: 0.5em 1em;
            background-color: #f9f9f9;
            font-style: italic;
        }}
        hr {{
            border: none;
            border-top: 2px solid #ddd;
            margin: 2.5em 0;
        }}
        a {{
            color: #0066cc;
            text-decoration: underline;
        }}
        ul, ol {{
            margin: 1em 0;
            padding-left: 2em;
        }}
        li {{
            margin: 0.5em 0;
        }}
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
    
    # Process first module only for demo (2 units)
    for mod_idx, module_url in enumerate(module_links[:1], 1):
        print(f"  Module {mod_idx}/{total_modules}: {module_url.split('/')[-2]}")
        
        mod_title, units = get_module_units(module_url)
        total_units = len(units)
        
        # MODULE HEADER with numbering
        module_header = f"Module ({mod_idx}/{total_modules}): {mod_title}"
        html_parts.append(f'''
<h2>{module_header}</h2>
''')
        
        # Process first 2 units for demo
        for unit_idx, unit_info in enumerate(units[:2], 1):
            unit_url = unit_info['url']
            print(f"    Unit {unit_idx}/{total_units}: {unit_url.split('/')[-1]}")
            
            unit_soup = get_soup(unit_url)
            if not unit_soup:
                continue
            
            unit_title = unit_soup.find('h1').get_text(strip=True) if unit_soup.find('h1') else unit_info.get('title', f"Unit {unit_idx}")
            
            # CONTEXT BREADCRUMB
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
    
    # Write sample HTML
    sample_output = 'sample_html_with_context_v2.html'
    with open(sample_output, 'w', encoding='utf-8') as f:
        f.write('\n'.join(html_parts))
    
    print(f"\n✓ Sample HTML saved: {sample_output}")
    print(f"  File size: {os.path.getsize(sample_output) / 1024:.1f} KB")
    
    # Convert to EPUB
    os.makedirs('epub_html_v2', exist_ok=True)
    epub_path = 'epub_html_v2/SAMPLE_v2_AZ-104_with_context.epub'
    
    cmd = [
        'pandoc', sample_output,
        '-o', epub_path,
        '-f', 'html',
        '-t', 'epub3',
        '--metadata', 'title=SAMPLE v2: AZ-104 with Context',
        '--metadata', 'author=Microsoft Learn',
        '--toc', '--toc-depth=3',
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✓ Sample EPUB saved: {epub_path}")
        print(f"  File size: {os.path.getsize(epub_path) / 1024:.1f} KB")
    else:
        print(f"✗ EPUB Error: {result.stderr}")
    
    # Show the key structure
    print("\n" + "=" * 60)
    print("KEY STRUCTURE ELEMENTS (showing navigation parts):")
    print("=" * 60)
    
    with open(sample_output, 'r') as f:
        content = f.read()
    
    # Find and display key structural elements
    import re
    
    # Extract h1, h2, h3, and context divs
    patterns = [
        (r'<h1>.*?</h1>', 'H1 (Learning Path Title)'),
        (r'<h2>.*?</h2>', 'H2 (Module Header)'),
        (r'<div class="context">.*?</div>', 'Context Breadcrumb'),
        (r'<h3>.*?</h3>', 'H3 (Unit Header)'),
    ]
    
    for pattern, label in patterns:
        matches = re.findall(pattern, content, re.DOTALL)
        for match in matches[:2]:  # Show first 2 of each
            # Clean up for display
            clean = re.sub(r'\s+', ' ', match).strip()
            if len(clean) > 100:
                clean = clean[:100] + '...'
            print(f"\n{label}:")
            print(f"  {clean}")


if __name__ == "__main__":
    create_sample_html_with_context()
