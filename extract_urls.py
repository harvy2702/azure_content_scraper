import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin
import re

# Configuration
BASE_URL = "https://learn.microsoft.com"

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

def extract_path_urls(lp_url, index):
    """Extracts URLs and TOC structure from a learning path."""
    print(f"Processing Learning Path {index}: {lp_url}")
    
    lp_soup = get_soup(lp_url)
    if not lp_soup:
        print(f"Failed to fetch learning path: {lp_url}")
        return

    lp_title_tag = lp_soup.find('h1')
    lp_title = lp_title_tag.get_text(strip=True) if lp_title_tag else f"Learning Path {index}"
    
    # Create filename prefix
    safe_title = re.sub(r'[^\w\s-]', '', lp_title).strip().lower()
    safe_title = re.sub(r'\s+', '_', safe_title)
    
    toc_filename = f"urls/{index:02d}_{safe_title}_toc.md"
    links_filename = f"urls/{index:02d}_{safe_title}_links.txt"
    
    print(f"  Title: {lp_title}")
    print(f"  TOC File: {toc_filename}")
    print(f"  Links File: {links_filename}")

    toc_lines = []
    all_unit_urls = []

    toc_lines.append(f"# Learning Path: {lp_title}")
    toc_lines.append(f"Source: {lp_url}\n")
    toc_lines.append("## Table of Contents\n")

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
        
        toc_lines.append(f"- {module_header}")
        
        unit_links = []
        unit_list = mod_soup.find('ul', id='unit-list') or mod_soup.find('div', class_='module-units')
        
        if unit_list:
            for a in unit_list.find_all('a', href=True):
                full_url = urljoin(module_url, a['href'])
                
                # Extract title directly from the link text
                # Sometimes the title is in a specific span, but get_text usually works well enough
                # We might want to clean up "Completed" or duration text if present, but let's keep it simple first
                unit_title = a.get_text(" ", strip=True)
                
                # Clean up common extra text like duration (e.g. "5 min") if it's at the end?
                # For now, just use the text.
                
                if full_url not in [u['url'] for u in unit_links]:
                    unit_links.append({'url': full_url, 'title': unit_title})
        else:
            # Fallback: try to find links that look like units
            for a in mod_soup.find_all('a', href=True):
                href = a['href']
                full_url = urljoin(module_url, href)
                if full_url.startswith(module_url) and full_url != module_url:
                     if full_url not in [u['url'] for u in unit_links]:
                        # In fallback, we might not have a good title without fetching
                        # But let's try to use the link text
                        unit_title = a.get_text(strip=True)
                        unit_links.append({'url': full_url, 'title': unit_title})

        print(f"      Found {len(unit_links)} Units.")
        
        total_units = len(unit_links)
        for j, unit in enumerate(unit_links, 1):
            unit_url = unit['url']
            unit_title = unit['title']
            
            # Clean up title if it contains newlines or excessive spaces
            unit_title = re.sub(r'\s+', ' ', unit_title).strip()
            
            unit_header = f"Unit ({j}/{total_units}): {unit_title}"
            
            toc_lines.append(f"  - {unit_header}")
            all_unit_urls.append(unit_url)
            
            # No sleep needed if we don't fetch!


    # Write TOC file
    with open(toc_filename, 'w', encoding='utf-8') as f:
        f.write('\n'.join(toc_lines))
            
    # Write Links file
    with open(links_filename, 'w', encoding='utf-8') as f:
        f.write('\n'.join(all_unit_urls))

    print(f"Completed: {lp_title}")

def main():
    if not os.path.exists('urls'):
        os.makedirs('urls')

    # Hardcoded list of learning paths based on the certification page
    learning_path_links = [
        # "https://learn.microsoft.com/en-us/training/paths/microsoft-azure-architect-design-prerequisites/",
        # "https://learn.microsoft.com/en-us/training/paths/design-identity-governance-monitor-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-data-storage-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-business-continuity-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/design-infranstructure-solutions/",
        "https://learn.microsoft.com/en-us/training/paths/azure-well-architected-framework/"
    ]

    print(f"Found {len(learning_path_links)} potential Learning Paths (Hardcoded).")
    
    # Adjust start index to 3 since we skipped 2
    for i, lp_url in enumerate(learning_path_links, 3):
        extract_path_urls(lp_url, i)

    print("All done!")

if __name__ == "__main__":
    main()
