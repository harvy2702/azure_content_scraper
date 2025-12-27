import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin
import markdownify
import re

# Configuration
BASE_URL = "https://learn.microsoft.com"
START_URL = "https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/"

def make_anchor(text):
    """Creates a GitHub/VSCode compatible markdown anchor."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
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
            '.page-navigation', '.feedback-section', '.module-unit-selector',
            '.unit-page-header-container', '.unit-page-learning-path-wayfinding',
            '.assessment-header', '.xp-tag', '.duration-tag', '.azure-metadata',
            '.contributors', '.recommendation-content', '.next-section',
            '.rating-container', '.site-footer', '.mobile-nav', '.toc',
            '.popover-container', '.ms-author', '.metadata',
            '.display-flex.justify-content-between.align-items-center',
            '#unit-placeholders', '#right-rail', 'nav', 'header', 'footer'
        ]
        
        for selector in unwanted_selectors:
            for unwanted in content_div.select(selector):
                unwanted.decompose()
        
        for div in content_div.find_all(['div', 'button', 'ul']):
            text = div.get_text(strip=True)
            if text in ["Add", "Add to plan", "Read in English", "Achievements", "Ask Learn"]:
                div.decompose()

        for img in content_div.find_all('img'):
            if img.get('src'):
                abs_url = urljoin(page_url, img['src'])
                img['src'] = abs_url
                if img.get('data-src'):
                    del img['data-src']
            
        return markdownify.markdownify(str(content_div), heading_style="ATX")
    return ""

def scrape_learning_path(lp_url, index):
    """Scrapes a single learning path and saves it to a file."""
    print(f"Processing Learning Path {index}: {lp_url}")
    
    lp_soup = get_soup(lp_url)
    if not lp_soup:
        print(f"Failed to fetch learning path: {lp_url}")
        return

    lp_title_tag = lp_soup.find('h1')
    lp_title = lp_title_tag.get_text(strip=True) if lp_title_tag else f"Learning Path {index}"
    
    # Create filename
    safe_title = re.sub(r'[^\w\s-]', '', lp_title).strip().lower()
    safe_title = re.sub(r'\s+', '_', safe_title)
    filename = f"{index:02d}_{safe_title}.md"
    temp_file = f"temp_{filename}"
    
    print(f"  Title: {lp_title}")
    print(f"  Output File: {filename}")

    toc_structure = []

    with open(temp_file, 'w', encoding='utf-8') as f:
        module_links = []
        for a in lp_soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(lp_url, href)
            if '/training/modules/' in full_url:
                if '?' in full_url:
                    full_url = full_url.split('?')[0]
                if full_url not in module_links:
                    module_links.append(full_url)
        
        print(f"  Found {len(module_links)} Modules.")
        
        total_modules = len(module_links)
        for i, module_url in enumerate(module_links, 1):
            print(f"    Module {i}/{total_modules}: {module_url}")
            mod_soup = get_soup(module_url)
            if not mod_soup:
                continue
            
            mod_title = mod_soup.find('h1').get_text(strip=True)
            module_header = f"Module ({i}/{total_modules}): {mod_title}"
            
            toc_structure.append({'title': module_header, 'units': []})
            f.write(f"\n## {module_header}\n\n")
            
            unit_links = []
            unit_list = mod_soup.find('ul', id='unit-list') or mod_soup.find('div', class_='module-units')
            
            if unit_list:
                for a in unit_list.find_all('a', href=True):
                    full_url = urljoin(module_url, a['href'])
                    if full_url not in unit_links:
                        unit_links.append(full_url)
            else:
                for a in mod_soup.find_all('a', href=True):
                    href = a['href']
                    full_url = urljoin(module_url, href)
                    if full_url.startswith(module_url) and full_url != module_url:
                         if full_url not in unit_links:
                                unit_links.append(full_url)

            print(f"      Found {len(unit_links)} Units.")
            
            total_units = len(unit_links)
            for j, unit_url in enumerate(unit_links, 1):
                print(f"        Unit {j}/{total_units}: {unit_url}")
                unit_soup = get_soup(unit_url)
                if not unit_soup:
                    continue
                
                unit_title = unit_soup.find('h1').get_text(strip=True)
                unit_header = f"Unit ({j}/{total_units}): {unit_title}"
                
                toc_structure[-1]['units'].append(unit_header)
                
                f.write(f"> **Context**: {module_header}\n\n")
                f.write(f"### {unit_header}\n\n")
                
                content = extract_content(unit_soup, unit_url)
                f.write(content)
                f.write("\n\n---\n\n")
                
                time.sleep(0.5)

    # Write final file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"# Learning Path: {lp_title}\n\n")
        f.write(f"Source: {lp_url}\n\n")
        
        f.write("## Table of Contents\n\n")
        for mod in toc_structure:
            anchor = make_anchor(mod['title'])
            f.write(f"- [{mod['title']}](#{anchor})\n")
            for unit in mod['units']:
                u_anchor = make_anchor(unit)
                f.write(f"  - [{unit}](#{u_anchor})\n")
        
        f.write("\n---\n\n")
        
        if os.path.exists(temp_file):
            with open(temp_file, 'r', encoding='utf-8') as temp:
                f.write(temp.read())
            os.remove(temp_file)
            
    print(f"Completed: {filename}")

def main():
    print(f"Starting scrape from {START_URL}")
    
    # Hardcoded list of learning paths based on the certification page
    learning_path_links = [
        "https://learn.microsoft.com/en-us/training/paths/microsoft-azure-architect-design-prerequisites/",
        "https://learn.microsoft.com/en-us/training/paths/design-identity-governance-monitor-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-data-storage-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-business-continuity-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-infranstructure-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/azure-well-architected-framework/"
    ]

    print(f"Found {len(learning_path_links)} potential Learning Paths (Hardcoded).")
    
    for i, lp_url in enumerate(learning_path_links, 1):
        scrape_learning_path(lp_url, i)

    print("All done!")




if __name__ == "__main__":
    main()
