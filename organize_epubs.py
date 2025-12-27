import os
import shutil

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

def organize_epubs():
    output_dir = "epub"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}")

    for item in files_to_convert:
        # Original EPUB filename (derived from MD filename)
        old_filename = item["filename"].replace(".md", ".epub")
        
        if not os.path.exists(old_filename):
            print(f"Skipping {old_filename}: File not found.")
            continue

        # Extract index from the original filename (first 2 chars)
        index = old_filename[:2]
        
        # Clean title for filename (remove commas, keep spaces)
        clean_title = item["title"].replace(",", "").replace(":", "")
        
        # New filename pattern: AZ-305 [index] Title.epub
        new_filename = f"AZ-305 {index} {clean_title}.epub"
        
        old_path = old_filename
        new_path = os.path.join(output_dir, new_filename)
        
        print(f"Moving: {old_path} -> {new_path}")
        shutil.move(old_path, new_path)

if __name__ == "__main__":
    organize_epubs()
