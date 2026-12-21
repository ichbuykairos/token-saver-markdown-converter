# token-saver-markdown-converter
Converts PDF, Word, PowerPoint, Excel and CSV files to Markdown to save tokens when working with AI.

Saving tokens is important, because AI has to read all the data. It is better to give AI the right format.

## Installation
You need to install the packages from `requirements.txt` to use the **token-saver-markdown-converter**.

```bash
pip install -r requirements.txt
```

## Usage
Coming soon.

## Running the tests
First install the development packages:

```bash
pip install -r requirements-dev.txt
```

Then start the tests:

```bash
python -m pytest
```

## Token savings
Tokens counted with tiktoken (encoding: `o200k_base`).

| File type | Before | After | Change |
|---|---|---|---|
| CSV | 79 | 103 | +30 % |
| PDF | not measured yet | | |

For CSV, Markdown needs more tokens. So it is better to use the CSV file directly.

## License
The license is **GNU Affero General Public License v3.0**. See the `LICENSE` file.