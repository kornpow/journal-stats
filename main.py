
import os
import re
import argparse
import logging
from datetime import datetime
from collections import Counter
import matplotlib.pyplot as plt

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def find_markdown_files(directory):
    logging.info(f"Searching for markdown files in {directory}...")
    markdown_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".md"):
                logging.info(f"Found file: {file}")
                markdown_files.append(os.path.join(root, file))
    return markdown_files

def parse_date(date_str):
    """Tries to parse a date string with multiple formats."""
    # Normalize separators to dashes
    date_str = date_str.replace('/', '-')
    for fmt in ("%Y-%m-%d", "%m-%d-%Y"):
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            pass
    raise ValueError(f"Date {date_str} is not in a recognized format.")

def main():
    parser = argparse.ArgumentParser(description="Generate a bar chart of journal entries over time.")
    parser.add_argument("folder_path", help="The path to the folder containing your journal entries.")
    args = parser.parse_args()

    markdown_files = find_markdown_files(args.folder_path)

    all_months = []
    for file_path in markdown_files:
        logging.info(f"Processing file: {file_path}")
        with open(file_path, "r") as f:
            for line in f:
                if line.startswith("# "):
                    # Regex for YYYY-MM-DD, YYYY/MM/DD, M/D/YYYY, MM/DD/YYYY
                    match = re.search(r"#\s*(\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}[-/]\d{1,2}[-/]\d{4})", line)
                    if match:
                        date_str = match.group(1).strip()
                        try:
                            dt = parse_date(date_str)
                            all_months.append(dt.strftime("%Y-%m"))
                            logging.info(f"Parsed date: {date_str} from file {file_path}")
                        except ValueError:
                            logging.warning(f"Could not parse date '{date_str}' in file {file_path}. Skipping.")

    month_counts = Counter(all_months)
    logging.info(f"Monthly counts: {month_counts}")

    if not month_counts:
        logging.warning("No dates found. Exiting.")
        return

    months = sorted(month_counts.keys())
    counts = [month_counts[month] for month in months]

    plt.figure(figsize=(10, 6))
    plt.bar(months, counts, width=0.8)
    plt.xlabel("Month")
    plt.ylabel("Number of Journal Entries")
    plt.title("Journal Entries by Month")
    plt.xticks(rotation=45)
    plt.tight_layout()

    output_path = "/Users/samkorn/Documents/repos/journal-stats/journal_stats.png"
    plt.savefig(output_path)
    logging.info(f"Journal stats plot created at {output_path}")

if __name__ == "__main__":
    main()
