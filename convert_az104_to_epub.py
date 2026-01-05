import subprocess
import os
import re

# AZ-104 Learning Path titles for EPUB naming
LEARNING_PATHS = [
    {"index": 1, "title": "Prerequisites for Azure Administrators"},
    {"index": 2, "title": "Manage Identities and Governance in Azure"},
    {"index": 3, "title": "Configure and Manage Virtual Networks for Azure Administrators"},
    {"index": 4, "title": "Implement and Manage Storage in Azure"},
    {"index": 5, "title": "Deploy and Manage Azure Compute Resources"},
    {"index": 6, "title": "Monitor and Back Up Azure Resources"},
]

def convert_to_epub():
    """Convert all AZ-104 markdown files to EPUB format."""
    
    # Create epub directory if it doesn't exist
    os.makedirs('epub', exist_ok=True)
    
    print("=== AZ-104 EPUB Converter ===\n")
    
    # Find all AZ-104 markdown files
    md_files = sorted([f for f in os.listdir('.') if f.startswith('0') and 'az-104' in f and f.endswith('.md')])
    
    print(f"Found {len(md_files)} markdown files to convert.\n")
    
    for i, md_file in enumerate(md_files):
        lp = LEARNING_PATHS[i]
        
        # Create EPUB filename: "AZ-104 01 Title.epub"
        epub_name = f"AZ-104 {lp['index']:02d} {lp['title']}.epub"
        epub_path = os.path.join('epub', epub_name)
        
        print(f"[{i+1}/{len(md_files)}] Converting: {md_file}")
        print(f"    -> {epub_name}")
        
        # Build pandoc command
        cmd = [
            'pandoc',
            md_file,
            '-o', epub_path,
            '--metadata', f"title=AZ-104: {lp['title']}",
            '--metadata', 'author=Microsoft Learn',
            '--toc',
            '--toc-depth=3'
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                # Get file size
                size = os.path.getsize(epub_path)
                size_mb = size / (1024 * 1024)
                print(f"    ✓ Success ({size_mb:.2f} MB)\n")
            else:
                print(f"    ✗ Error: {result.stderr}\n")
        except FileNotFoundError:
            print("    ✗ Error: Pandoc not found. Please install it with: brew install pandoc\n")
            return
    
    print("=== Conversion Complete ===")
    print(f"\nEPUB files saved to: {os.path.abspath('epub')}/")
    
    # List all generated files
    print("\nGenerated files:")
    for f in sorted(os.listdir('epub')):
        if f.endswith('.epub') and f.startswith('AZ-104'):
            size = os.path.getsize(os.path.join('epub', f)) / (1024 * 1024)
            print(f"  - {f} ({size:.2f} MB)")


if __name__ == "__main__":
    convert_to_epub()
