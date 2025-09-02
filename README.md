# Journal Stats

This script generates a bar chart visualizing the number of journal entries over time.

## Setup

1.  **Create a virtual environment:**
    ```bash
    python3 -m venv journal-venv
    ```

2.  **Activate the virtual environment:**
    ```bash
    source journal-venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install uv
    uv pip install matplotlib
    ```

## Usage

To generate the chart, run the `main.py` script and provide the path to the folder containing your journal entries:

```bash
python3 main.py /path/to/your/journals
```

For example:

```bash
python3 main.py ./journals
```

The script will generate a `journal_stats.png` file in the root of the project.
