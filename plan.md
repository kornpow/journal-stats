## Plan: Journal Entry Visualization

1.  **Find all markdown files**: Recursively search for all `.md` files in the current project.
2.  **Create a Python script `main.py`**: This script will handle the logic.
    -   Read all markdown files found in step 1.
    -   For each file, extract all lines that start with `# `.
    -   Parse the date from each of these lines. I'll assume a format like `# YYYY-MM-DD`. If the format is different, I'll adjust.
    -   Aggregate the counts of journal entries per day.
    -   Use `matplotlib` to create a bar chart showing the number of journal entries over time.
    -   Save the chart to a file named `journal_stats.png`.
3.  **Execute the Python script.**
4.  **Show the user the `journal_stats.png` image.**
