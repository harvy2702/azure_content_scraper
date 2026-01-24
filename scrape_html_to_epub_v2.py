"""
AZ-104 HTML to EPUB Direct Converter (v2)

This version includes:
- Module numbering with totals: "Module (1/3)"
- Unit numbering with totals: "Unit (1/6)"  
- Context breadcrumbs before each unit
- Clean HTML extraction
- E-reader optimized styling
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
        return ""
    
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
            for attr in ['data-src', 'loading', 'data-bi-name', 'data-linktype']:
                if img.get(attr):
                    del img[attr]
    
    # Fix link URLs
    for a in content.find_all('a'):
        if a.get('href') and not a['href'].startswith(('http', '#', 'mailto:')):
            a['href'] = urljoin(page_url, a['href'])
        for attr in ['data-bi-name', 'data-linktype', 'data-check-hidden']:
            if a.get(attr):
                del a[attr]
    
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


def get_html_header(lp_title):
    """Returns the HTML header with e-reader optimized styling."""
    return f'''<!DOCTYPE html>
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
'''


def create_epub_from_html(lp_info, output_dir="epub_html_v2"):
    """
    Scrapes a learning path and creates EPUB directly from HTML.
    Includes module/unit numbering and context breadcrumbs.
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
    
    total_modules = len(module_links)
    print(f"Found {total_modules} modules")
    
    # Create temp directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        html_parts = []
        
        # HTML header
        html_parts.append(get_html_header(lp_title))
        
        # Title page
        html_parts.append(f'''
<h1>Learning Path: AZ-104: {lp_title}</h1>
<p><strong>Source:</strong> <a href="{lp_url}">{lp_url}</a></p>
<hr>
''')
        
        # Process each module
        for mod_idx, module_url in enumerate(module_links, 1):
            print(f"  Module {mod_idx}/{total_modules}: {module_url.split('/')[-2]}")
            
            mod_title, units = get_module_units(module_url)
            if not mod_title:
                continue
                
            total_units = len(units)
            
            # MODULE HEADER with numbering
            module_header = f"Module ({mod_idx}/{total_modules}): {mod_title}"
            html_parts.append(f'''
<h2>{module_header}</h2>
''')
            
            # Process each unit
            for unit_idx, unit_info in enumerate(units, 1):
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
        
        # Write HTML file
        html_file = os.path.join(temp_dir, 'content.html')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(html_parts))
        
        print(f"\n  HTML created: {os.path.getsize(html_file) / 1024:.1f} KB")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Convert to EPUB
        epub_name = f"AZ-104 {lp_index:02d} {lp_title}.epub"
        epub_path = os.path.join(output_dir, epub_name)
        
        print(f"  Converting to EPUB...")
        
        cmd = [
            'pandoc', html_file,
            '-o', epub_path,
            '-f', 'html',
            '-t', 'epub3',
            '--metadata', f'title=AZ-104: {lp_title}',
            '--metadata', 'author=Microsoft Learn',
            '--metadata', 'lang=en',
            '--toc', '--toc-depth=3',
            '--epub-chapter-level=2',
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
        shutil.rmtree(temp_dir, ignore_errors=True)


def main():
    """Main function to process all learning paths."""
    print("=" * 60)
    print("AZ-104 HTML → EPUB Converter (v2 with Context)")
    print("=" * 60)
    print("\nFeatures:")
    print("  • Module numbering: Module (1/3)")
    print("  • Unit numbering: Unit (1/6)")
    print("  • Context breadcrumbs before each unit")
    print("  • Clean HTML extraction")
    print("  • E-reader optimized styling")
    
    output_dir = "epub_html_v2"
    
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
        total_size = 0
        for f in sorted(os.listdir(output_dir)):
            if f.endswith('.epub') and f.startswith('AZ-104'):
                size = os.path.getsize(os.path.join(output_dir, f))
                total_size += size
                print(f"  • {f} ({size / (1024*1024):.2f} MB)")
        print(f"\nTotal size: {total_size / (1024*1024):.2f} MB")


if __name__ == "__main__":
    main()
