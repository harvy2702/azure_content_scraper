import subprocess
import os

# Configuration: Map filenames to Book Titles
files_to_convert = [
    {
        "filename": "01_az-305_microsoft_azure_architect_design_prerequisites.md",
        "title": "Microsoft Azure Architect Design Prerequisites"
    },
    {
        "filename": "02_az-305_design_identity_governance_and_monitor_solutions.md",
        "title": "Design Identity, Governance, and Monitor Solutions"
    },
    {
        "filename": "03_az-305_design_data_storage_solutions.md",
        "title": "Design Data Storage Solutions"
    },
    {
        "filename": "04_az-305_design_business_continuity_solutions.md",
        "title": "Design Business Continuity Solutions"
    },
    {
        "filename": "05_az-305_design_infrastructure_solutions.md",
        "title": "Design Infrastructure Solutions"
    },
    {
        "filename": "06_build_great_solutions_with_the_microsoft_azure_well-architected_framework.md",
        "title": "Build Great Solutions with the Microsoft Azure Well-Architected Framework"
    }
]

def convert_to_epub():
    print("Starting batch conversion to EPUB...")
    
    for item in files_to_convert:
        md_file = item["filename"]
        title = item["title"]
        epub_file = md_file.replace(".md", ".epub")
        
        if not os.path.exists(md_file):
            print(f"Skipping {md_file}: File not found.")
            continue
            
        print(f"Converting: {md_file} -> {epub_file}")
        print(f"  Title: {title}")
        
        command = [
            "pandoc",
            md_file,
            "-o", epub_file,
            f"--metadata=title:{title}",
            "--metadata=author:Microsoft",
            "--toc"
        ]
        
        try:
            subprocess.run(command, check=True)
            print("  Success!")
        except subprocess.CalledProcessError as e:
            print(f"  Error converting {md_file}: {e}")
        except FileNotFoundError:
            print("  Error: Pandoc not found. Please ensure pandoc is installed and in your PATH.")
            return

    print("\nBatch conversion complete!")

if __name__ == "__main__":
    convert_to_epub()
