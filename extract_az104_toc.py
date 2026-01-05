import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urljoin
import markdownify
import re

# Configuration
BASE_URL = "https://learn.microsoft.com"

# AZ-104 Learning Paths (6 total)
LEARNING_PATHS = [
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-administrator-prerequisites/",
        "title": "AZ-104: Prerequisites for Azure administrators"
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-identities-governance/",
        "title": "AZ-104: Manage identities and governance in Azure"
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-virtual-networks/",
        "title": "AZ-104: Configure and manage virtual networks for Azure administrators"
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-storage/",
        "title": "AZ-104: Implement and manage storage in Azure"
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-manage-compute-resources/",
        "title": "AZ-104: Deploy and manage Azure compute resources"
    },
    {
        "url": "https://learn.microsoft.com/en-us/training/paths/az-104-monitor-backup-resources/",
        "title": "AZ-104: Monitor and backup Azure resources"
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

def make_anchor(text):
    """Creates a GitHub/VSCode compatible markdown anchor."""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text

def get_module_info(module_url):
    """Gets module title and all unit URLs."""
    soup = get_soup(module_url)
    if not soup:
        return None, []
    
    title = soup.find('h1').get_text(strip=True) if soup.find('h1') else "Unknown Module"
    
    unit_links = []
    unit_list = soup.find('ul', id='unit-list') or soup.find('div', class_='module-units')
    
    if unit_list:
        for a in unit_list.find_all('a', href=True):
            full_url = urljoin(module_url, a['href'])
            unit_text = a.get_text(strip=True)
            if full_url not in [u['url'] for u in unit_links]:
                unit_links.append({'url': full_url, 'title': unit_text})
    else:
        for a in soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(module_url, href)
            if full_url.startswith(module_url) and full_url != module_url:
                if full_url not in [u['url'] for u in unit_links]:
                    unit_links.append({'url': full_url, 'title': a.get_text(strip=True)})
    
    return title, unit_links

def get_introduction_content(intro_url):
    """Gets the introduction content from the first unit."""
    soup = get_soup(intro_url)
    if not soup:
        return ""
    return extract_content(soup, intro_url)

def main():
    """Build comprehensive TOC for entire AZ-104 certification."""
    
    print("=" * 60)
    print("AZ-104 Azure Administrator - Complete TOC Builder")
    print("=" * 60)
    
    certification_data = []
    all_urls = []
    
    # Collect all data
    for lp_idx, lp in enumerate(LEARNING_PATHS, 1):
        print(f"\n[{lp_idx}/{len(LEARNING_PATHS)}] Processing: {lp['title']}")
        
        lp_soup = get_soup(lp['url'])
        if not lp_soup:
            continue
        
        # Get all module URLs for this learning path
        module_links = []
        for a in lp_soup.find_all('a', href=True):
            href = a['href']
            full_url = urljoin(lp['url'], href)
            if '/training/modules/' in full_url:
                if '?' in full_url:
                    full_url = full_url.split('?')[0]
                if full_url not in module_links:
                    module_links.append(full_url)
        
        print(f"  Found {len(module_links)} modules")
        
        lp_data = {
            'title': lp['title'],
            'url': lp['url'],
            'modules': []
        }
        all_urls.append(lp['url'])
        
        for mod_idx, mod_url in enumerate(module_links, 1):
            print(f"    Module {mod_idx}/{len(module_links)}: {mod_url.split('/')[-2]}")
            
            mod_title, units = get_module_info(mod_url)
            
            # Get introduction content (first unit)
            intro_content = ""
            intro_url = ""
            if units:
                intro_url = units[0]['url']
                print(f"      Getting introduction from: {intro_url.split('/')[-1]}")
                intro_content = get_introduction_content(intro_url)
            
            mod_data = {
                'title': mod_title,
                'url': mod_url,
                'intro_url': intro_url,
                'intro_content': intro_content,
                'units': units
            }
            lp_data['modules'].append(mod_data)
            all_urls.append(mod_url)
            
            for unit in units:
                all_urls.append(unit['url'])
            
            time.sleep(0.3)
        
        certification_data.append(lp_data)
        time.sleep(0.5)
    
    # Create output directory
    os.makedirs('urls', exist_ok=True)
    
    # Write comprehensive TOC markdown
    toc_file = 'az-104_complete_toc.md'
    print(f"\nWriting TOC to {toc_file}...")
    
    with open(toc_file, 'w', encoding='utf-8') as f:
        f.write("# AZ-104: Microsoft Azure Administrator\n\n")
        f.write("## Certification Overview\n\n")
        f.write("This course teaches IT Professionals how to manage their Azure subscriptions, ")
        f.write("secure identities, administer the infrastructure, configure virtual networking, ")
        f.write("connect Azure and on-premises sites, manage network traffic, implement storage ")
        f.write("solutions, create and scale virtual machines, implement web apps and containers, ")
        f.write("back up and share data, and monitor your solution.\n\n")
        f.write("**Course URL**: https://learn.microsoft.com/en-us/training/courses/az-104t00\n\n")
        f.write("---\n\n")
        
        # Master Table of Contents
        f.write("## Complete Table of Contents\n\n")
        
        total_modules = 0
        total_units = 0
        
        for lp_idx, lp in enumerate(certification_data, 1):
            anchor = make_anchor(f"path-{lp_idx}-{lp['title']}")
            f.write(f"### Learning Path {lp_idx}: [{lp['title']}](#{anchor})\n\n")
            
            for mod_idx, mod in enumerate(lp['modules'], 1):
                mod_anchor = make_anchor(f"module-{lp_idx}-{mod_idx}-{mod['title']}")
                f.write(f"- **Module {mod_idx}**: [{mod['title']}](#{mod_anchor})\n")
                total_modules += 1
                
                for unit_idx, unit in enumerate(mod['units'], 1):
                    f.write(f"  - Unit {unit_idx}: {unit['title']}\n")
                    total_units += 1
            
            f.write("\n")
        
        f.write(f"\n**Total**: {len(certification_data)} Learning Paths, {total_modules} Modules, {total_units} Units\n\n")
        f.write("---\n\n")
        
        # Detailed sections with introductions
        f.write("## Learning Paths with Module Introductions\n\n")
        
        for lp_idx, lp in enumerate(certification_data, 1):
            anchor = make_anchor(f"path-{lp_idx}-{lp['title']}")
            f.write(f"## <a id=\"{anchor}\"></a>Learning Path {lp_idx}: {lp['title']}\n\n")
            f.write(f"**URL**: {lp['url']}\n\n")
            
            for mod_idx, mod in enumerate(lp['modules'], 1):
                mod_anchor = make_anchor(f"module-{lp_idx}-{mod_idx}-{mod['title']}")
                f.write(f"### <a id=\"{mod_anchor}\"></a>Module {lp_idx}.{mod_idx}: {mod['title']}\n\n")
                f.write(f"**Module URL**: {mod['url']}\n\n")
                
                if mod['units']:
                    f.write("**Units in this module:**\n")
                    for unit_idx, unit in enumerate(mod['units'], 1):
                        f.write(f"- {unit_idx}. [{unit['title']}]({unit['url']})\n")
                    f.write("\n")
                
                if mod['intro_content']:
                    f.write("#### Introduction\n\n")
                    f.write(mod['intro_content'])
                    f.write("\n\n")
                
                f.write("---\n\n")
    
    print(f"Created: {toc_file}")
    
    # Write all URLs to a separate file
    urls_file = 'urls/az-104_all_urls.txt'
    with open(urls_file, 'w', encoding='utf-8') as f:
        for url in all_urls:
            f.write(url + '\n')
    
    print(f"Created: {urls_file} ({len(all_urls)} URLs)")
    
    print("\n" + "=" * 60)
    print("DONE!")
    print(f"Total Learning Paths: {len(certification_data)}")
    print(f"Total Modules: {total_modules}")
    print(f"Total Units: {total_units}")
    print("=" * 60)


if __name__ == "__main__":
    main()
