# Azure Content Scraper & EPUB Generator Instructions

This project is designed to scrape Microsoft Learn content for the AZ-305 certification and convert it into offline-readable formats (Markdown and EPUB) suitable for e-readers like Kindle.

## 1. Prerequisites & Tools

The following tools and libraries are used in this project:

### Core Tools
*   **Python 3.x**: The primary scripting language.
*   **Pandoc**: A universal document converter used to generate EPUB files from Markdown.
    *   *Installation (macOS)*: `brew install pandoc`
    *   *Installation (Windows)*: `winget install pandoc` or download from [pandoc.org](https://pandoc.org/).

### Python Libraries
*   **requests**: For making HTTP requests to fetch web pages.
*   **beautifulsoup4**: For parsing HTML content and extracting specific sections.
*   **markdownify**: For converting HTML content into clean Markdown format.

## 2. Project Structure

*   `scrape_azure_content.py`: The main script that scrapes the 6 learning paths and generates Markdown files.
*   `extract_urls.py`: A utility script to extract just the URLs and Table of Contents for use with tools like NotebookLM.
*   `convert_to_epub.py`: A script that uses Pandoc to batch convert the generated Markdown files into EPUBs with proper metadata.
*   `organize_epubs.py`: A script to rename and move the generated EPUBs into a clean `epub/` folder with a specific naming convention.
*   `requirements.txt`: Lists the Python dependencies.

## 3. Workflow & Techniques

### Step 1: Scraping Content (`scrape_azure_content.py`)
*   **Technique**: The script iterates through a hardcoded list of Learning Path URLs.
*   **Logic**:
    1.  Fetches the Learning Path page to build a Table of Contents (Modules -> Units).
    2.  Visits each Unit URL.
    3.  **Cleaning**: Uses `BeautifulSoup` to remove clutter (nav bars, headers, footers, "Add to plan" buttons) using CSS selectors.
    4.  **Image Handling**: Converts relative image URLs to absolute URLs (`urljoin`) so they point to the live Microsoft servers.
    5.  **Formatting**: Converts the cleaned HTML to Markdown using `markdownify` with ATX-style headers.
    6.  **Output**: Saves a single comprehensive Markdown file for each Learning Path.

### Step 2: Converting to EPUB (`convert_to_epub.py`)
*   **Technique**: Uses `subprocess` to call the `pandoc` command-line tool.
*   **Command**:
    ```bash
    pandoc input.md -o output.epub --metadata title="Book Title" --metadata author="Microsoft" --toc
    ```
*   **Key Features**:
    *   **--toc**: Automatically generates a clickable Table of Contents in the EPUB.
    *   **Metadata**: Sets the book title and author so it appears correctly in e-readers.
    *   **Image Embedding**: Pandoc automatically downloads the remote images found in the Markdown and embeds them inside the EPUB container for offline viewing.

### Step 3: Organization (`organize_epubs.py`)
*   **Technique**: Uses Python's `shutil` and `os` modules.
*   **Logic**: Renames the raw filenames (e.g., `01_az-305_...epub`) to a more readable format (e.g., `AZ-305 01 Title.epub`) and moves them into a dedicated `epub/` folder.

## 4. How to Run

1.  **Setup Environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Scrape Content**:
    ```bash
    python scrape_azure_content.py
    ```
    *Result*: Generates 6 `.md` files in the root folder.

3.  **Convert to EPUB**:
    ```bash
    python convert_to_epub.py
    ```
    *Result*: Generates 6 `.epub` files in the root folder.

4.  **Organize Files**:
    ```bash
    python organize_epubs.py
    ```
    *Result*: Moves and renames files into the `epub/` folder.

## 5. Troubleshooting

*   **Missing Images in EPUB**: Ensure you have an active internet connection when running `convert_to_epub.py`, as Pandoc needs to fetch the images.
*   **Pandoc Not Found**: Make sure Pandoc is installed and added to your system's PATH.
*   **Dynamic Content**: If Microsoft changes their HTML structure, the CSS selectors in `scrape_azure_content.py` (inside `extract_content` function) may need updating.
