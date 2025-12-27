import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin
import markdownify
import re

# Configuration
BASE_URL = "https://learn.microsoft.com"
TARGET_LP_URL = "https://learn.microsoft.com/en-us/training/paths/design-identity-governance-monitor-solutions/"
OUTPUT_FILE = "single_path_demo.md"
TEMP_FILE = "temp_body.md"

def make_anchor(text):
    """Creates a GitHub/VSCode compatible markdown anchor."""
    # Lowercase
    text = text.lower()
    # Remove non-alphanumeric (excluding spaces and hyphens)
    text = re.sub(r'[^\w\s-]', '', text)
    # Replace spaces with hyphens
    text = re.sub(r'\s+', '-', text)
    return text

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

def extract_content(soup, page_url):
    """Extracts the main content from a unit page."""
    content_div = soup.find('div', class_='unit-content') or soup.find('main', id='main')
    
    if content_div:
        # Remove unwanted elements
        unwanted_selectors = [
            # Classes
            '.page-navigation', 
            '.feedback-section', 
            '.module-unit-selector',
            '.unit-page-header-container',
            '.unit-page-learning-path-wayfinding',
            '.assessment-header',
            '.xp-tag',
            '.duration-tag',
            '.azure-metadata',
            '.contributors',
            '.recommendation-content',
            '.next-section',
            '.rating-container',
            '.site-footer',
            '.mobile-nav',
            '.toc',
            '.popover-container',
            '.ms-author',
            '.metadata',
            '.display-flex.justify-content-between.align-items-center', # Common header container
            # IDs
            '#unit-placeholders',
            '#right-rail',
            # Tags
            'nav',
            'header',
            'footer'
        ]
        
        for selector in unwanted_selectors:
            for unwanted in content_div.select(selector):
                unwanted.decompose()
        
        # Remove elements containing specific text (heuristic for "Add to plan", etc.)
        for div in content_div.find_all(['div', 'button', 'ul']):
            text = div.get_text(strip=True)
            if text in ["Add", "Add to plan", "Read in English", "Achievements", "Ask Learn"]:
                div.decompose()

        # Fix Image URLs
        for img in content_div.find_all('img'):
            if img.get('src'):
                # Convert relative URL to absolute URL
                # We use page_url as base to handle relative paths correctly
                abs_url = urljoin(page_url, img['src'])
                img['src'] = abs_url
                
                # Remove lazy loading attributes that might confuse markdownify
                if img.get('data-src'):
                    del img['data-src']
            
        # Convert to markdown
        return markdownify.markdownify(str(content_div), heading_style="ATX")
    return ""

def main():
    print(f"Starting scrape for Learning Path: {TARGET_LP_URL}")
    
    toc_structure = [] # List of dicts: {'title': str, 'units': [str]}

    # First pass: Scrape content to temp file and build TOC structure
    with open(TEMP_FILE, 'w', encoding='utf-8') as f:
        lp_soup = get_soup(TARGET_LP_URL)
        if not lp_soup:
            print("Failed to fetch learning path page.")
            return
        
        # Debug: Print title and some content to verify we are on the right page
        print(f"Page Title: {lp_soup.title.string if lp_soup.title else 'No Title'}")
        
        lp_title_tag = lp_soup.find('h1')
        if lp_title_tag:
            lp_title = lp_title_tag.get_text(strip=True)
        else:
            lp_title = "Unknown Learning Path"
            
        # We don't write the main header to temp file, we'll write it to final file later
        
        # Find Modules in this Learning Path
        module_links = []
        # The structure for modules in a learning path usually involves links to /training/modules/
        # Debug: print all links found
        print("Links found:")
        for a in lp_soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(TARGET_LP_URL, href) # Resolve relative to the LP URL, not BASE_URL
            
            # print(f"Link: {href} -> {full_url}")
            
            if '/training/modules/' in full_url:
                # Remove query parameters for cleaner URLs
                if '?' in full_url:
                    full_url = full_url.split('?')[0]
                
                if full_url not in module_links:
                    module_links.append(full_url)
        
        print(f"Found {len(module_links)} Modules.")
        
        total_modules = len(module_links)
        for i, module_url in enumerate(module_links, 1):
            print(f"  Processing Module {i}/{total_modules}: {module_url}")
            mod_soup = get_soup(module_url)
            if not mod_soup:
                continue
            
            mod_title = mod_soup.find('h1').get_text(strip=True)
            module_header = f"Module ({i}/{total_modules}): {mod_title}"
            
            # Add to TOC
            toc_structure.append({'title': module_header, 'units': []})
            
            f.write(f"\n## {module_header}\n\n")
            
            # Find Units in this Module
            unit_links = []
            unit_list = mod_soup.find('ul', id='unit-list') or mod_soup.find('div', class_='module-units')
            
            if unit_list:
                for a in unit_list.find_all('a', href=True):
                    full_url = urljoin(module_url, a['href']) # Resolve relative to module URL
                    if full_url not in unit_links:
                        unit_links.append(full_url)
            else:
                 # Fallback
                for a in mod_soup.find_all('a', href=True):
                    href = a['href']
                    # Check if it looks like a unit link (usually just a number-name)
                    # and resolve relative to module_url
                    full_url = urljoin(module_url, href)
                    
                    # Heuristic: unit links usually start with the module url
                    if full_url.startswith(module_url) and full_url != module_url:
                         if full_url not in unit_links:
                                unit_links.append(full_url)

            print(f"    Found {len(unit_links)} Units.")
            
            total_units = len(unit_links)
            for j, unit_url in enumerate(unit_links, 1):
                print(f"      Fetching Unit {j}/{total_units}: {unit_url}")
                unit_soup = get_soup(unit_url)
                if not unit_soup:
                    continue
                
                unit_title = unit_soup.find('h1').get_text(strip=True)
                unit_header = f"Unit ({j}/{total_units}): {unit_title}"
                
                # Add to TOC
                toc_structure[-1]['units'].append(unit_header)
                
                # Add context header above unit
                f.write(f"> **Context**: {module_header}\n\n")
                f.write(f"### {unit_header}\n\n")
                
                content = extract_content(unit_soup, unit_url)
                f.write(content)
                f.write("\n\n---\n\n")
                
                time.sleep(0.5)

    # Second pass: Write final file with TOC
    print("Generating final file with Table of Contents...")
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(f"# Learning Path: {lp_title}\n\n")
        f.write(f"Source: {TARGET_LP_URL}\n\n")
        
        f.write("## Table of Contents\n\n")
        for mod in toc_structure:
            anchor = make_anchor(mod['title'])
            f.write(f"- [{mod['title']}](#{anchor})\n")
            for unit in mod['units']:
                u_anchor = make_anchor(unit)
                f.write(f"  - [{unit}](#{u_anchor})\n")
        
        f.write("\n---\n\n")
        
        # Append body content
        if os.path.exists(TEMP_FILE):
            with open(TEMP_FILE, 'r', encoding='utf-8') as temp:
                f.write(temp.read())
            os.remove(TEMP_FILE)

    print(f"Done! Content saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
