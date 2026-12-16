# DataFrame Textual

A powerful, interactive terminal-based viewer/editor for CSV/TSV/Excel/[Parquet](https://parquet.apache.org/)/JSON/[NDJSON](https://jsonlines.org/)/[Vortex](https://vortex.dev/) built with Python, [Polars](https://pola.rs/), and [Textual](https://textual.textualize.io/). Inspired by [VisiData](https://www.visidata.org/), this tool provides smooth keyboard navigation, data manipulation, and a clean interface for exploring, analyzing, and plotting tabular data directly in terminal with multi-tab support for multiple files!

![Screenshot](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/main-table.png)

## Features

### Data Viewing

- 🚀 **Fast Loading** - Powered by [Polars](https://pola.rs) for efficient batch data handling
- 🎨 **Rich Terminal UI** - Beautiful, color-coded columns with auto-detected data types (e.g., integer, float, string)
- ⌨️ **Comprehensive Keyboard Navigation** - Intuitive controls with fully customizable key bindings (mostly [VisiData](https://www.visidata.org/) compatible)
- 📄 **Flexible Input** - Read from files and/or stdin (pipes/redirects) in various formats
- 🔄 **Smart Pagination** - Lazy load rows on demand for handling large datasets
- 📌 **Freeze Rows/Columns** - Keep important rows and columns visible while scrolling
- 📊 **Plotting** - Draw line, scatter, box, bar, histogram, and confusion matrix plots via [plotext](https://github.com/piccolomo/plotext)

### Data Manipulation

- 📝 **Data Editing** - Edit cells, delete rows, reorder columns, and beyond
- 🧹 **Data Cleaning** - Handle nulls, clean values, cast types, and remove duplicate rows
- 🔍 **Search & Filter** - Find values, highlight matches, and filter selected rows
- ↔️ **Column/Row Reordering** - Move columns and rows with simple keyboard shortcuts
- 📈 **Sorting & Statistics** - Multi-column sorting, frequency distribution, and histogram analysis
- 💾 **Save & Undo** - Save edits back to file with full undo/redo support

### Advanced Features

- 📂 **Multi-File Support** - Open multiple files in separate tabs
- 🔄 **Tab Management** - Seamlessly switch between open files with keyboard shortcuts
- 🔗 **Table Joins** - Join two tables into a new tab
- 📑 **Duplicate Tab** - Create a copy of the current tab with the same data
- 🐍 **Embedded Python Console** - Inspect and transform the active table directly in app
- 📸 **Take Screenshot** - Capture terminal view as a SVG image

## Installation

### Using pip

```bash
# Install from PyPI
pip install dataframe-textual
```

This installs an executable `dv`.

### Using [uv](https://docs.astral.sh/uv/)

```bash
# Install from PyPI
uv tool install dataframe-textual

# Install from GitHub
uv tool install https://github.com/need47/dataframe-textual.git

# Run once with uvx without installing locally
uvx dataframe-textual <csvfile>
```

### Development installation

```bash
# Clone the repository
git clone https://github.com/need47/dataframe-textual.git
cd dataframe-textual

# Install from local source with development and extra dependencies
pip install -e ".[dev,extra]"
```

## Usage

### Basic Usage - Single File

```bash
# Open one file
dv pokemon.csv
```

### Multi-File Usage - Multiple Tabs

```bash
# Open multiple files in tabs
dv file1.csv file2.csv file3.csv

# Open multiple sheets in an Excel file as separate tabs
dv file.xlsx

# Mix files and stdin
dv data1.tsv < data2.tsv
```

### Multi-File Usage - Single Tab

```bash

# Read all parquet files (must be of same format and same structure) into one single table
dv *.parquet --all-in-one
```

## Command Line Options

```
usage: dv [-h] [-V] [-d DELIMITER] [-f FORMAT] [-F [FIELDS ...]] [-H [HEADER ...]] [-L [N]] [-I] [-T] [-E] [-C [C]] [-Q [C]] [-K N] [-A N] [-M [N]] [-N NULL [NULL ...]]
          [--encoding {utf8,utf8-lossy}] [--shape] [--theme [THEME]] [--all-in-one] [--expr EXPR] [--sql SQL] [-o [OUTPUT]]
          [files ...]

TUI viewer/editor for tabular data (e.g., CSV/Excel)

positional arguments:
  files                 Files or directories to view (or read from stdin)

options:
  -h, --help            show this help message and exit
  -V, --version         show program's version number and exit
  -d, --delimiter DELIMITER
                        Specify the delimiter of the input files (must be a single character, e.g., | or ;). By default, the delimiter is inferred from the file
                        extension. If reading from stdin, the delimiter must be specified unless it is tab delimited
  -f, --format FORMAT   Specify the format of the input files (e.g., csv). By default, the format is inferred from the file extension. If reading from stdin, the format
                        must be specified unless it is tab delimited
  -F, --fields [FIELDS ...]
                        When used without values, list available fields. Otherwise, read only specified fields
  -H, --header [HEADER ...]
                        Specify header info. When reading CSV/TSV. If used without values, assumes no header. Otherwise, use provided values as column header (e.g., -H
                        col1 col2 col3)
  -L, --infer_schema_length [N]
                        Number of rows to use for inferring schema when reading CSV/TSV. Defaults to 100. When used without value, uses all rows for schema inference
                        (can be slow for large files)
  -I, --no-inference    Do not infer data types when reading CSV/TSV. All values will be of string type
  -T, --truncate-ragged-lines
                        Truncate ragged lines when reading CSV/TSV
  -E, --ignore-errors   Ignore errors when reading CSV/TSV
  -C, --comment-prefix [C]
                        Skip comment lines starting with C when reading CSV/TSV
  -Q, --quote-char [C]  Use C as quote character for reading CSV/TSV. When used without value, disables special handling of quote characters
  -K, --skip-lines N    Skip first N lines when reading CSV/TSV
  -A, --skip-rows-after-header N
                        Skip N rows after header when reading CSV/TSV
  -M, --n-rows [N]      Read maximum rows
  -N, --null NULL [NULL ...]
                        Values to interpret as null values when reading CSV/TSV
  --encoding {utf8,utf8-lossy}
                        Specify the encoding of the input files (only applicable to delimited files). Defaults to utf8
  --shape               Display the shape (n_rows x n_cols) of input file
  --theme [THEME]       Set the theme for the application. If used without value, show available themes
  --all-in-one, --one   Read all files (must be of same format and same structure) into one single table
  --expr EXPR           Specify a Polars expression to filter data (e.g., $age > 30)
  --sql SQL             Specify a SQL query to execute on the input file (e.g., to select and filter data)
  -o, --output [OUTPUT]
                        Output file (optionally modified) with specified format, which is inferred from file extension (e.g., .csv, .xlsx). If the format cannot be
                        inferred, falls back to the format of the input file. When used without value (or with -), writes to stdout
```

### CLI Examples

```bash
# Open a file
dv data.csv

# List a directory
dv data/

# Compressed files are supported
dv data.csv.gz
dv data.csv.zst

# List a ZIP archive
dv archive.zip

# Open a member inside a ZIP archive
dv archive.zip/data/file.csv

# Read from stdin (default to TSV)
cat data.tsv | dv
dv < data.tsv

# Specify delimiter
dv data.txt -d '|'

# Specify format
dv data.json -f ndjson

# View headless CSV file
dv data_no_header.csv -H

# View headless CSV file with provided header
dv data_no_header.csv -H country ip requests

# Skip first 3 rows (e.g., metadata)
dv data_with_meta.csv -K 3

# Skip 1 row after header (e.g., units row)
dv data_with_units.csv -A 1

# Skip 3 rows before header and 1 row after
dv messy_scientific_data.csv -K 3 -A 1

# Skip comment lines (or just -C)
dv commented_data.csv -C '#'

# Disable type inference for faster loading
dv large_data.csv -I

# Ignore parsing errors in malformed CSV
dv data_with_errors.csv -E

# Treat specific values as null (e.g., 'NA', 'N/A')
dv data.csv -N NA N/A

# Use different quote character (e.g., single quote for CSV)
dv data.csv -Q "'"

# Disable quote character processing for TSV with embedded quotes
dv data.tsv -Q

# Choose the `monokai` theme
dv data.csv --theme monokai

# Show column headers
dv data.csv -F

# Read only specific columns: 'name', 'age', first column, and last column
dv data.csv -F name age 1 -1

# Read all files (must be of same format and same structure) into one single table
dv data-1.csv data-2.csv --all-in-one

# Filter rows before opening the TUI using a Polars expression
dv data.csv --expr '$age > 30'

# Filter data using SQL query (use 'self' as the table name)
dv data.csv --sql 'SELECT * FROM self WHERE age > 30'

# Convert to other format
dv data.csv -o data.parquet
```

## Keyboard Shortcuts

Shortcuts are a single key, a modifier combo (e.g., `Shift+G`), or a **leader sequence** starting with `g` or `z` (e.g., `g/`, `g_`, `zQ`).

**How Leader Mode Works:**

- Press the leader key `g` or `z` to activate the mode — a 3-second timeout begins
- Press the next key within the timeout to execute the combined command
- If no second key is pressed within 3 seconds, leader mode is cancelled.

**Important:** press `z` then `Ctrl+H` to open a **Commands** tab, where all commands and keybindings can be viewed and modified. In this tab, edit a `Leader` or `Key` cell with `e` or double-click to capture the next key press as the binding. Save the Commands tab to persist changes.

![Commands](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/commands.png)

### Memorize `g` vs `z` Quickly

Use this as a practical memory aid (not a strict rule):

- `g` often means broader scope, global-style behavior, or toward left/up.
- `z` is often the opposite: narrower/specific variants, toward right/down, or transform-style/less common actions.

Why this helps:

- In alphabet order, `g` comes before `z`, so it is easier to remember `g` as global/earlier/wider and `z` as later/narrower.
- This pattern appears repeatedly in the command registry and default keybinding registry.

Useful examples from current bindings:

- Scope widening:
  - `,` selects matching rows in current column, while `g,` selects in all columns.
  - `/` searches current column, while `g/` searches all columns.
  - `?` searches backward in current column, while `g?` searches backward in all columns.
- Left/up vs right/down:
  - `g*` delete current column and those before (left), while `z*` deletes current column and those after (right).
  - `gd` delete current row and those above, while `zd` deletes current row and those below.
  - `gb` move tab left, while `zb` moves tab right.
- Specific/transform-style variants under `z`:
  - `z/` and `z?` search with cursor value (specialized variant).
  - `z:` joins selected columns.
  - `zT` transposes rows/columns.
  - `z@` adds a hyperlink from a URL template to the current column or clears an existing one.

**Tip**: Learn the base key first, then its `g` and `z` variants as a small family.

### App-Level Controls

#### File & Tab Management

| Key            | Action                                                     |
| -------------- | ---------------------------------------------------------- |
| `q`            | Quit current tab (prompts to save unsaved changes) or view |
| `gq`           | Quit all tabs then app (prompts to save unsaved changes)   |
| `Ctrl+Q`       | Force quit app (discards unsaved changes)                  |
| `gB`           | Toggle tab bar visibility                                  |
| `B`            | Previous tab                                               |
| `zB`           | Jump to last focused tab                                   |
| `b`            | Next tab                                                   |
| `gb`           | Move current tab left (wrap to last)                       |
| `zb`           | Move current tab right (wrap to first)                     |
| `Ctrl+T`       | Save current tab (or current view) to file                 |
| `Ctrl+S`       | Save all tabs to file                                      |
| `w`            | Save current tab to file (overwrite without prompt)        |
| `gw`           | Save all tabs to file (overwrite without prompt)           |
| `Ctrl+D`       | Duplicate current tab                                      |
| `Ctrl+O`       | Open file in a new tab                                     |
| `Ctrl+N`       | Create new tab from Polars expression                      |
| `Double-click` | Rename tab                                                 |

**Tips:**

- Tabs with unsaved changes are indicated with a bright background
- Closing a tab with unsaved changes triggers a save prompt

#### View & Settings

| Key                       | Action                               |
| ------------------------- | ------------------------------------ |
| `F1`                      | Toggle help panel                    |
| `S`                       | Show information for all open tabs   |
| `z Ctrl+H` / `zBackspace` | Show all commands and key bindings   |
| `Ctrl+P` -> `Screenshot`  | Capture terminal view as a SVG image |
| `gT`                      | Select theme                         |

#### Join Tables

| Key | Action                         |
| --- | ------------------------------ |
| `&` | Join two tables into a new tab |

---

### Table-Level Controls

#### Undo/Redo/Reset

| Key       | Action                  |
| --------- | ----------------------- |
| `u` / `U` | Undo last action        |
| `R`       | Redo last undone action |
| `gU`      | Reset to initial state  |

#### Navigation

| Key                                               | Action                              |
| ------------------------------------------------- | ----------------------------------- |
| `gg`                                              | Go to first row                     |
| `G`                                               | Go to last row                      |
| `Ctrl+G`                                          | Go to specific row                  |
| `←` / `↓` / `↑` / `→`                             | Move left/down/up/right             |
| `h` / `j` / `k` / `l`                             | Move left/down/up/right (Vim-style) |
| `gh` / `g←`                                       | Scroll to leftmost column           |
| `gj` / `g↓`                                       | Scroll to last row                  |
| `gk` / `g↑`                                       | Scroll to first row                 |
| `gl` / `g→`                                       | Scroll to rightmost column          |
| `Home` / `End`                                    | Go to first/last column             |
| `Ctrl+Home` / `Ctrl+End`                          | Go to page top/bottom               |
| `PageUp` / `Ctrl+B`                               | Page backward                       |
| `PageDown` / `Ctrl+F`                             | Page forward                        |
| `MouseScrollUp` / `MouseScrollDown`               | Scroll vertically                   |
| `Ctrl + MouseScrollUp` / `Ctrl + MouseScrollDown` | Scroll horizontally                 |

#### Display

| Key               | Action                                                                    |
| ----------------- | ------------------------------------------------------------------------- |
| `Enter`           | Show row details, or open a directory/archive listing member              |
| `zEnter`          | Open a listing member without schema inference, using utf8-lossy encoding |
| `Tab`             | Show current cell details                                                 |
| `C`               | Show metadata for all columns (name and data type)                        |
| `F`               | Show frequency distribution for current or selected columns               |
| `I`               | Show statistics for current column                                        |
| `gI`              | Show statistics for all columns                                           |
| `=`               | Show histogram for current column                                         |
| `g=`              | Show histogram for current column with custom bins                        |
| `z=`              | Toggle inline bar chart display for current numeric column                |
| `-` (minus)       | Hide selected columns or current column                                   |
| `g-` (minus)      | Hide current column and all columns before it                             |
| `z-` (minus)      | Hide current column and all columns after it                              |
| `gv`              | Show all hidden columns                                                   |
| `$`               | Toggle 1-based column index prefixes                                      |
| `z!`              | Toggle freeze rows and/or columns                                         |
| `_` (underscore)  | Toggle column full width for current column                               |
| `g_` (underscore) | Toggle column full width for all string/list columns                      |
| `z_` (underscore) | Resize current column                                                     |
| `z,`              | Toggle thousand separator for current column                              |
| `<`               | Decrease float precision for current column                               |
| `>`               | Increase float precision for current column                               |
| `g^`              | Set current row as the new header row                                     |
| `Shift+Tab`       | Cycle cursor type (cell -> row -> column)                                 |

#### Plotting

| Key  | Action                                                                 |
| ---- | ---------------------------------------------------------------------- |
| `pl` | Line plot: one numeric column against row position, or selected x/y    |
| `ps` | Scatter plot: one numeric column against row position, or selected x/y |
| `po` | Box plot for selected numeric columns, or the current column           |
| `pb` | Bar plot for selected numeric columns; a selected string column is x   |
| `ph` | Histogram for selected numeric columns, or the current column          |
| `pc` | Confusion matrix from two selected string columns                      |
| `pm` | Heatmap for selected numeric columns, or all visible columns           |

Plot keys are leader sequences: press `p`, then the second key. They require the optional `plotext` package; install it with `pip install plotext`.

#### Editing

| Key            | Action                                                                    |
| -------------- | ------------------------------------------------------------------------- |
| `Double-click` | Edit cell or rename column header                                         |
| `Delete`       | Clear current cell (set to NULL)                                          |
| `Shift+Delete` | Clear current column (set matching cells to NULL)                         |
| `e`            | Edit current cell (respects data type)                                    |
| `E`            | Edit entire column with value/expression                                  |
| `a`            | Add a column from a string template after current                         |
| `A`            | Add a column with name and value/expression                               |
| `i`            | Add an index column after current                                         |
| `z@`           | Add hyperlink from a URL template or clear an existing one                |
| `^`            | Rename current column                                                     |
| `*`            | Delete selected columns or current column                                 |
| `g*`           | Delete current column and all columns before it                           |
| `z*`           | Delete current column and all columns after it                            |
| `d`            | Delete current row                                                        |
| `gd`           | Delete current row and all those above                                    |
| `zd`           | Delete current row and all those below                                    |
| `D`            | Duplicate current row                                                     |
| `zD`           | Duplicate current column                                                  |
| `zU`           | Remove duplicate rows (keep first occurrence)                             |
| `:`            | Split current string column into a new column by delimiter                |
| `g:`           | Glue items of a list column into a string column by delimiter             |
| `z:`           | Join all selected columns into a new string column by delimiter           |
| `Ctrl+U`       | Convert current or selected string column(s) to uppercase                 |
| `Ctrl+L`       | Convert current or selected string column(s) to lowercase                 |
| `zSpace`       | Strip leading and trailing whitespaces in current string column           |
| `zf`           | Fill null values in current column with a value                           |
| `gf`           | Fill null values in all columns with a value                              |
| `(`            | Expand current list column into indexed columns (e.g. `col[1]`, `col[2]`) |
| `)`            | Contract indexed sibling columns (`col[N]`) back into a list column       |
| `z(`           | Explode current list column into multiple rows                            |
| `z)`           | Implode current column into a list column                                 |
| `zT`           | Transpose table (swap rows and columns)                                   |

#### Row/Column Selection

| Key              | Action                                                                         |
| ---------------- | ------------------------------------------------------------------------------ |
| `,`              | Select rows with cell matches or those matching cursor value in current column |
| `g,`             | Select rows with cell matches or those matching cursor value in all columns    |
| `\|` (pipe)      | Select rows where expression matches in current column                         |
| `g\|`            | Select rows where expression matches in all columns                            |
| `\`              | Deselect selected rows where expression matches in current column              |
| `g\`             | Deselect selected rows where expression matches in all columns                 |
| `{`              | Go to previous selected row                                                    |
| `}`              | Go to next selected row                                                        |
| `s`              | Select/deselect current row                                                    |
| `gs`             | Select current row and all rows above                                          |
| `zs`             | Select current row and all rows below                                          |
| `gu`             | Deselect all rows                                                              |
| `'` (apostrophe) | Select/deselect current column                                                 |
| `g'`             | Select current column and all columns to the left                              |
| `z'`             | Select current column and all columns to the right                             |
| `t`              | Toggle row selections (invert)                                                 |
| `T`              | Clear all row/column selections and cell matches                               |

Column selections retain the order in which columns are selected, not their left-to-right table order. Each selected column header shows a check mark with a subscript number indicating its position in the selection. Deselecting and reselecting a column moves it to the end of selection. Selection order may affect subsequent operations. For example, scatter plot uses the first two selected columns as x and y.

#### Find & Replace

| Key  | Action                                                          |
| ---- | --------------------------------------------------------------- |
| `/`  | Search forward in current column with expression                |
| `g/` | Search forward in all columns with expression                   |
| `z/` | Search forward in current column with cursor value              |
| `?`  | Search backward in current column with expression               |
| `g?` | Search backward in all columns with expression                  |
| `z?` | Search backward in current column with cursor value             |
| `;`  | Search cursor value in all columns and go to first match        |
| `n`  | Go to next matching cell                                        |
| `N`  | Go to previous matching cell                                    |
| `r`  | Find and replace in current column (interactive or replace all) |
| `gr` | Find and replace in all columns (interactive or replace all)    |

#### Filter & Collect

| Key                | Action                                                 |
| ------------------ | ------------------------------------------------------ |
| `v`                | Filter rows with cursor value in the current column    |
| `V`                | Filter rows with specified value or expression         |
| `f`                | Filter rows using values in the current column         |
| `.`                | Filter rows with non-null values in the current column |
| `z.`               | Filter rows with null values in the current column     |
| `"` (double quote) | Collect rows/columns to a new tab                      |

#### Sorting (supporting multiple columns)

| Key | Action                         |
| --- | ------------------------------ |
| `[` | Sort current column ascending  |
| `]` | Sort current column descending |

#### Reordering

| Key               | Action                         |
| ----------------- | ------------------------------ |
| `H` / `Shift+←`   | Move current column left       |
| `J` / `Shift+↓`   | Move current row down          |
| `K` / `Shift+↑`   | Move current row up            |
| `L` / `Shift+→`   | Move current column right      |
| `gH` / `gShift+←` | Move column to start           |
| `gJ` / `gShift+↓` | Move row to bottom             |
| `gK` / `gShift+↑` | Move row to top                |
| `gL` / `gShift+→` | Move column to end             |
| `!`               | Pin column to start and freeze |

#### Type Casting

| Key  | Action                         |
| ---- | ------------------------------ |
| `~`  | Cast current column to string  |
| `@`  | Cast current column to date    |
| `#`  | Cast current column to integer |
| `%`  | Cast current column to float   |
| `z#` | Cast current column to boolean |

#### Copy

| Key      | Action                                |
| -------- | ------------------------------------- |
| `c`      | Copy current cell to clipboard        |
| `Ctrl+C` | Copy column to clipboard              |
| `Ctrl+R` | Copy row to clipboard (tab-separated) |

#### SQL & Advanced

| Key      | Action                                                     |
| -------- | ---------------------------------------------------------- |
| `Q`      | SQL query interface (full SQL query with syntax highlight) |
| `zQ`     | SQL query interface (select columns & where clause)        |
| `Space`  | Toggle Python console                                      |
| `gSpace` | Run a command by name with optional arguments              |

## Features in Detail

### 1. Undo/Redo/Reset

These actions are the fastest way to get out of trouble after a mistaken edit, delete, sort, filter, or other table change.

- `u` / `U`: Undo the last action and restore the previous state.
- `R`: Redo the last undone action.
- `gU`: Reset the table to its original loaded state if you want to start over.

### 2. Display & UI

Columns are automatically styled based on their data types (auto-inferred):

| Data Type | Text Color | Alignment |
| --------- | ---------- | --------- |
| integer   | Cyan       | right     |
| float     | Yellow     | right     |
| string    | Green      | left      |
| boolean   | Blue       | centered  |
| temporal  | Magenta    | left      |

These controls change how the table is shown without changing the underlying data.

- `-`: Hide selected columns, or the current column if nothing is selected.
- `g-`: Hide the current column and all columns before it.
- `z-`: Hide the current column and all columns after it.
- `gv`: Show all hidden columns.
- `z!`: Freeze rows and/or columns to keep important areas visible while scrolling.
- `$`: Toggle a 1-based index prefix in visible column headers such as `1_colname`.
- `_`: Toggle full width for the current column.
- `g_`: Toggle full width for all string/list columns.
- `z_`: Resize the current column from a prompt.
- `z,`: Toggle the thousand separator for the current numeric column.
- `<` / `>`: Decrease or increase float precision for the current float column. Each column keeps its own precision setting, and `0` means the default full display.
- `z=`: Toggle inline bar chart display for the current numeric column. When active, each cell is rendered as a Rich `Bar`, normalized to that column's min/max range. Press `z=` again to restore normal value display.

### 3. Modal Screen

Several features open a **modal screen** (an overlay table) for inspection or interaction. The following modals share a common set of keyboard shortcuts:

| Modal Screen    | Opened With | Purpose                                    |
| --------------- | ----------- | ------------------------------------------ |
| Sheets Overview | `S`         | Summary of all open tabs                   |
| Column Metadata | `C`         | Column name, data type, and width          |
| Row Detail      | `Enter`     | All column values for one row              |
| Cell Detail     | `Tab`       | Drill into a single cell value             |
| Frequency       | `F`         | Value distribution for a column            |
| Statistics      | `I` / `gI`  | Summary statistics for column or dataframe |
| Histogram       | `=` / `g=`  | Numeric distribution as histogram          |

**Common keys available in all modal screens:**

| Key            | Action                                       |
| -------------- | -------------------------------------------- |
| `q` / `Escape` | Close the modal                              |
| `gg`           | Scroll to top                                |
| `G`            | Scroll to bottom                             |
| `[`            | Sort by current column ascending             |
| `]`            | Sort by current column descending            |
| `,`            | Toggle thousand separator for numeric values |
| `Shift+Tab`    | Cycle cursor type (cell → row → column)      |
| `T`            | Open modal data as a new tab                 |
| `Ctrl+S`       | Save the modal table to file                 |

Individual modals may add extra keys on top of these (documented in each subsection below).

### 4. Sheets Overview

Press `S` to open a modal providing a summary view of all currently opened tabs.

![Sheets](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/sheets.png)

The modal displays a table with the following columns:

| Column       | Description             |
| ------------ | ----------------------- |
| **Tab**      | Display name of the tab |
| **#Rows**    | Total number of rows    |
| **#Cols**    | Number of columns       |
| **Filename** | Source file path        |

**Keys inside the modal:**

| Key     | Action                                                      |
| ------- | ----------------------------------------------------------- |
| `Enter` | Close the modal and switch to the tab under the cursor      |
| `e`     | Rename the tab under the cursor                             |
| `d`     | Close the tab under the cursor (prompts if unsaved changes) |
| `s`     | Select or deselect the tab under the cursor                 |
| `&`     | Join exactly two selected tabs into a new tab               |

This is useful for quickly navigating between tabs, reviewing file sizes at a glance, closing tabs you no longer need without switching to them first, or selecting two tabs and pressing `&` to open the join-table modal.

### 5. Column Overview

Press `C` to open a modal displaying details for all columns:

- **Column** - Column name
- **Type** - Data type (e.g., Int64, String, Float64, Boolean)
- **Width** - Column width

**Keys inside the modal**

- Press `Enter` to jump to the selected column in the main table and close the modal
- Press `F` to show the frequency table for the selected column
- Press `I` to show the statistics table for the selected column
- Press `J` or `Shift+↓` to move the selected column right (and move the metadata row down)
- Press `K` or `Shift+↑` to move the selected column left (and move the metadata row up)
- Press `e` to rename, resize, or cast the selected column
- Press `d` to delete the selected column from the main table
- Press `s` to toggle the selection of a column
- Press `"` to collect the selected column(s) from the main table to a new tab

### 6. Column Statistics

Show summary statistics such as count, unique count, null count, mean, median, standard deviation, min, max, sum, and etc.

- `I` shows statistics for the current column
- `gI` shows statistics for all columns in the dataframe

![Column statistics](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/column-statistics.png)

This is useful for:

- Understanding data distributions and overall column behavior
- Identifying outliers and anomalies
- Checking data quality quickly
- Reviewing summary statistics
- Comparing columns at a glance

### 7. Row Detail View

Press `Enter` on a data row to open a modal showing all column values for that row. In a directory or archive listing, `Enter` opens the selected member instead.
Useful for examining wide table where columns don't fit well on screen.

![Row detail](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/row-detail.png)

**Keys inside the modal**:

- Press `v` to **filter** all rows containing the selected column value
- Press `"` to **collect** all rows containing the selected column value to a new tab
- Press `{` to show the previous row
- Press `}` to show the next row
- Press `F` to show the frequency table for the selected column
- Press `I` to show the statistics table for the selected column
- Press `Tab` to open a cell-detail modal for the selected field

### 8. Cell Detail View

Press `Tab` in the main table to inspect the current cell in its own modal for complex data or long text

You can also press `Tab` from the Row Detail modal to drill into the selected field.

Inside the cell-detail modal, press `Tab` again on the selected row/column to keep drilling into nested values.

- Scalar values are displayed inline. For long text, press `Tab` again to view the full content in a multi-line modal.
- String values are split into multiple rows using `|` by default
- List-like values are expanded into a one-column table
- Dict-like values are shown as key/value columns

### 9. Frequency Distribution

Press `F` to see value distributions for the current column. If multiple columns are selected, it shows frequency of value combinations across those selected columns.

![Frequency distribution](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/frequency-distribution.png)

**Keys inside the modal**:

- Press `v` to **filter** rows matching the selected value (or selected value combinations)
- Press `"` to **collect** rows matching the selected value (or selected value combinations) to a new tab
- Press `s` to select or deselect the current frequency row

This is useful for:

- Understanding value distributions
- Quickly filtering to specific values
- Identifying rare or common values
- Finding the most/least frequent entries

### 10. Row/Column Selection

The application provides multiple ways to select rows (for filtering or collecting) and columns (for hiding or deleting):

- `,` - Select rows with cell matches or those matching cursor value in current column (respects data type)
- `g,` - Select rows with cell matches or those matching cursor value in all columns
- `|` - Select rows where expression matches in the current column
- `g|` - Select rows where expression matches in all columns
- `\` - Deselect currently selected rows where expression matches in the current column
- `g\` - Deselect currently selected rows where expression matches in all columns
- `s` - Select/deselect current row
- `gs` - Select current row and all rows above
- `zs` - Select current row and all rows below
- `gu` - Deselect all rows
- `'` (apostrophe) - Select/deselect current column
- `g'` - Select current column and all columns to the left
- `z'` - Select current column and all columns to the right
- `t` - Flip selections of all rows
- `T` - Clear all row selections, column selections, and cell matches
- `{` - Go to previous selected row
- `}` - Go to next selected row

**Advanced Options**:

When searching, you can use checkboxes in the dialog to enable:

- Match option `Nocase` for case-insensitive matching
- Match option `Whole` to match full text
- Match option `Literal` to ignore special regex characters
- Match option `Reverse` to perform reverse match

These options work with plain text searches. Use Polars regex patterns in expressions for more control. For example, use `(?i)` prefix in regex (e.g., `(?i)john`) for case-insensitive matching.

**Quick Tips:**

- Search results highlight matching rows in **red**
- Use expression for advanced selection (e.g., $attack > $defense)
- Type-aware matching automatically converts values. Resort to string comparison if conversion fails

### 11. Find & Replace

Find by value/expression and highlight matching cells:

- `/` - Search forward in current column with expression
- `g/` - Search forward in all columns with expression
- `z/` - Search forward in current column with cursor value
- `?` - Search backward in current column with expression
- `g?` - Search backward in all columns with expression
- `z?` - Search backward in current column with cursor value
- `;` - Search cursor value in all columns and go to first match
- `n` - Go to next matching cell
- `N` - Go to previous matching cell

Replace values in current column (`r`) or in all columns (`gr`).

**How It Works:**

When you press `r` or `gr`, enter:

1. **Find term**: Value or expression to search for (done by string value)
2. **Replace term**: Replacement value
3. **Matching options**:
   - `Nocase` for case-insensitive matching
   - `Whole` to match full text
   - `Literal` to ignore special regex characters
   - `Reverse` to perform reverse match
4. **Replace mode**: All at once or interactive review

**Replace All**:

- Replaces all matches with one operation
- Shows confirmation with match count

**Replace Interactive**:

- Review each match one at a time (confirm, skip, or cancel)
- Shows progress

**Tips:**

- Search are done by string value (i.e., ignoring data type)
- Type `NULL` to find or replace null values

### 12. Filter & Collect

Both actions work on a subset of the original dataframe, but they serve different workflows.

**Filtering options**:

**Basic Filter** (`v`):

- Opens the chose subset as a derived view inside the current workflow
- Edits made in the filtered view still apply to the original dataframe
- Press `Ctrl+T` to save the current view to a file
- Press `q` to leave the filtered view and return to the main table

**Advanced Filter** (`V`):

- Opens a dialog for value-based or expression-based filtering
- Useful when you want to define the subset directly

![Advanced Filter](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/advanced-filter.png)

**Column Filter** (`f`):

- Opens a type-aware filter dialog for the current column
- Numeric columns support `=`, `!=`, `<`, `<=`, `>=`, and `>`
- String columns support exact match, prefix, suffix, contains, and regex matching
- Boolean columns support true, false, and null filtering
- Temporal columns support the same comparison operators as numeric columns
- List columns support exact-list matching and item membership checks such as "contains"

![Column Filter](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/column-filter.png)

**Collect** (`"`):

- Creates a separate tab containing only the chosen rows and/or columns
- The collected tab is independent from the source dataframe
- Edits in the collected tab do not modify the original table

For **Basic Filter** (`v`) and **Collect** (`"`), rows are chosen in this order:

- Use selected rows if any are present
- Otherwise, use rows with active matches from search or find
- Otherwise, use rows whose current-column value matches the current cell

### 13. Sorting

- Press `[` to sort current column ascending
- Press `]` to sort current column descending
- Multi-column sorting supported (press multiple times on different columns)
- Press same key twice to remove the current column from sorting

![Sorting](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/sort-column.png)

### 14. Editing

Editing covers cell updates, structural table changes, and quick cleanup.

- `e` or **Double-click**: Edit the current cell with type-aware validation.
- `^` or **Double-click** column header: Rename the current column.
- `d`: Delete the selected rows, or the current row if none is selected.
- `gd`: Delete the current row and all rows above it.
- `zd`: Delete the current row and all rows below it.
- `*`: Delete selected columns, or the current column if none is selected.
- `g*`: Delete the current column and all columns to its left.
- `z*`: Delete the current column and all columns to its right.
- `a`: Add a column after the current column using a string template. The dialog defaults to a selected `NULL` value, creating an empty column if left unchanged. For example, `prefix-$_-$name` combines literal text with the current column and the `name` column. Templates also support `$1`, `$2`, and other 1-based column indices.
- `A`: Add a column after the current column using a value or expression such as `$age * 2`.
- `i`: Add an index column after the current column.
- `z@`: Add a hyperlink from a URL template to the current column or clear an existing one.
- `D`: Duplicate the current row.
- `zD`: Duplicate the current column using a `_copy` suffix.
- `zU`: Remove duplicate rows while keeping the first occurrence, based on visible-column values.
- `:`: Split the current string column into a new list column using a delimiter.
- `(`: Expand the current list column into indexed columns named like `colname[1]`, `colname[2]`, etc.
- `)`: Contract those indexed sibling columns back into a single list column. Position the cursor on any sibling (e.g. `colname[2]`) and press `)` to merge all `colname[N]` columns back into `colname`.
- `Ctrl+U`: Convert the current column, or all selected columns that are string type, to uppercase.
- `Ctrl+L`: Convert the current column, or all selected columns that are string type, to lowercase.
- `zSpace`: Strip leading and trailing whitespaces in the current string column.

**Edit Cell expressions:** Instead of a literal value, enter a Polars expression such as `$_.mean()`, `$price.max()`, or `pl.lit(42)`. `$_` refers to the current column; see [Polars Expressions](#18-polars-expressions) for other references. The expression is evaluated against the current dataframe and must produce exactly one value. For example, `$_.mean()` uses the column mean. The result is converted to the edited column's data type. Invalid expressions or conversions are reported in the dialog.

### 15. Column & Row Reordering

**Move Columns**: `Shift+←` and `Shift+→`

- Swaps adjacent columns
- `H` and `L` provide the same left/right movement
- `gH` / `gShift+←` moves column to start
- `gL` / `gShift+→` moves column to end
- Reorder is preserved when saving

**Move Rows**: `Shift+↑` and `Shift+↓`

- Swaps adjacent rows
- `J` and `K` provide the same down/up movement
- `gK` / `gShift+↑` moves row to top
- `gJ` / `gShift+↓` moves row to bottom
- Reorder is preserved when saving

**Pin Column**: `!`

- Moves the current column to the leftmost unfrozen position and freezes it
- If columns are already frozen, appends to the frozen set

### 16. Save File

The application provides save actions for the current tab (or active view) and all tabs.

**Save Current Tab** (`Ctrl+T`):

- Saves the active tab to file
- If currently in a derived/filtered view, saves the current view instead
- Useful when you want to export only the dataframe you are currently working on

**Save All Tabs** (`Ctrl+S`):

- Saves every open tab to file
- Useful after editing multiple datasets in the same session

The output format is determined by the file extension, making it easy to convert between formats such as CSV, TSV, Parquet, or Excel.

![Save File](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/save-file.png)

### 17. Clipboard Operations

Copies value to system clipboard with `pbcopy` on macOS and `xclip` on Linux.

**Note**: may require a X server to work.

- Press `c` to copy cursor value
- Press `Ctrl+C` to copy column values
- Press `Ctrl+R` to copy row values (delimited by tab)
- Hold `Shift` to select with mouse

### 18. [Polars Expressions](https://docs.pola.rs/api/python/stable/reference/expressions/index.html)

Complex values, filters, and advanced operations can be specified via Polars expressions, with the following adaptions for convenience:

**Column References:**

- `$_` - Current column (based on cursor position)
- `$1`, `$2`, etc. - Column by 1-based index
- `$age`, `$salary` - Column by name (use actual column names)
- `` $`col name` `` - Column by name with spaces (backtick quoted)

**Row References:**

- `$#` - Current row index (1-based)

**DataFrame References:**

- `self` - Current dataframe

**Basic Comparisons:**

- `$_ > 50` - Current column greater than 50
- `$salary >= 100000` - Salary at least 100,000
- `$age < 30` - Age less than 30
- `$status == 'active'` - Status exactly matches 'active'
- `$name != 'Unknown'` - Name is not 'Unknown'
- `$# <= 10` - Top 10 rows

**Logical Operators:**

- `&` - AND
- `|` - OR
- `~` - NOT

**Practical Examples:**

- `($age < 30) & ($status == 'active')` - Age less than 30 AND status is active
- `($name == 'Alice') | ($name == 'Bob')` - Name is Alice or Bob
- `$salary / 1000 >= 50` - Salary divided by 1,000 is at least 50
- `($department == 'Sales') & ($bonus > 5000)` - Sales department with bonus over 5,000
- `($score >= 80) & ($score <= 90)` - Score between 80 and 90
- `~($status == 'inactive')` - Status is not inactive
- `$revenue > $expenses` - Revenue exceeds expenses
- ``$`product id` > 100`` - Product ID with spaces in column name greater than 100
- `self.drop(RID).is_duplicated()` - Duplicate rows (note: the internal RID column must be excluded)

**String Operations:** ([Polars string API reference](https://docs.pola.rs/api/python/stable/reference/series/string.html))

- `$name.str.contains("John")` - Name contains "John" (case-sensitive)
- `$name.str.contains("(?i)john")` - Name contains "john" (case-insensitive)
- `$email.str.ends_with("@company.com")` - Email ends with domain
- `$code.str.starts_with("ABC")` - Code starts with "ABC"
- `$name.str.len_chars() < 7` - Length of name shorter than 7
- `$name.str.to_lowercase() == "alice"` - Match regardless of letter case
- `$name.str.strip_chars() == "Alice"` - Ignore leading and trailing whitespace
- `$description.str.replace("old", "new") == "new value"` - Replace the first occurrence
- `$description.str.replace_all("old", "new").str.contains("new")` - Replace all occurrences, then check the result
- `$code.str.slice(0, 3) == "ABC"` - First three characters match "ABC"
- `$path.str.split("/").list.last() == "report.csv"` - Last slash-separated part is "report.csv"
- `$text.str.contains(r"\d+")` - Text contains one or more digits (regex)

**Number Operations:**

- `$age * 2 > 100` - Double age greater than 100
- `($salary + $bonus) > 150000` - Total compensation over 150,000
- `$percentage >= 50` - Percentage at least 50%

**List Operations:** ([Polars list API reference](https://docs.pola.rs/api/python/stable/reference/series/list.html))

- `$tags.list.contains("python")` - List column contains the value "python"
- `$scores.list.len() > 3` - List has more than 3 elements
- `$scores.list.max() >= 90` - Largest element at least 90
- `$scores.list.min() < 10` - Smallest element less than 10
- `$scores.list.sum() > 100` - Sum of elements greater than 100
- `$scores.list.mean() >= 75` - Average of elements at least 75
- `$items.list.first() == 'A'` - First element is 'A'
- `$items.list.last() != 'Z'` - Last element is not 'Z'
- `$items.list.get(1) == 'B'` - Second element (0-based index) is 'B'

**Null Handling:**

- `$column.is_null()` - Find null values
- `$column.is_not_null()` - Find non-null values
- `NULL` - a value to represent null for convenience

**Tips:**

- Use column indices (e.g., `$1`, `$2`) for faster column access.
- Use column names that match exactly (case-sensitive)
- Use parentheses to clarify complex expressions: `($a & $b) | ($c & $d)`

### 19. Column Hyperlinks

Press `z@` to add a hyperlink from a URL template to the current column or clear an existing one. To replace a template, clear it with `z@`, then press `z@` again to enter the new template. The displayed cell values and underlying dataframe remain unchanged. Ctrl/Cmd-click a cell to open its link in a terminal that supports hyperlinks.

The template applies to the whole column, even when it is added in a filtered view. Links are generated from current values as rows are displayed; a null placeholder produces no link. Hyperlinks are display state and are not saved to exported files. Some operations that rebuild the dataframe clear the links; undo and redo restore hyperlink changes, including clearing a template.

**Template Placeholders:**

The link template supports multiple placeholder types for maximum flexibility:

- **`$_`** - Current column, e.g., `https://example.com/search/$_` - Uses values from the current column
- **`$1`, `$2`, `$3`, etc.** - Column by 1-based position index, e.g., `https://example.com/product/$1/details/$2` - Uses 1st and 2nd columns
- **`$name`** - Column by name (use actual column names), e.g., `https://example.com/$region/$city/data` - Uses `region` and `city` columns
- **Backtick-quoted name** - Use ``$`column name` `` to reference a column with spaces or punctuation, e.g., ``https://example.com/$`product id` ``.
- **`$#`** - The row's internal ID (zero-based in link templates and preserved when filtering). In Polars expressions, `$#` is converted to a 1-based row number.

**Features:**

- **Multiple Placeholders**: Mix and match placeholders in a single template
- **URL Prefix**: Automatically prepends `https://` if URL doesn't start with `https://`, `http://`, or `ftp://`

### 20. Join Tables

Press `&` from the main table to open the join-table modal. The modal lets you choose the left and right tables, select matching key columns from each side, choose the join type, and create the joined result as a new tab.

You can also start from the Sheets Overview: press `S`, select exactly two tabs with `s`, then press `&` to open the same join-table modal with those two tables pre-selected.

Supported join types include inner, left, right, full, semi, and anti joins. Select the same number of key columns on both sides before pressing **Join**.

![Join Table](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/join-table.png)

### 21. SQL Interface

The SQL interface provides two modes for querying your dataframe:

#### Advanced SQL Interface (`Q`)

Execute complete SQL queries for advanced data manipulation:

- Write full SQL queries with standard [SQL syntax](https://docs.pola.rs/api/python/stable/reference/sql/index.html)
- Access to all SQL capabilities for complex transformations
- Always use `self` as the table name
- Syntax highlighted

![SQL Interface](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/sql-query.png)

**Examples:**

```sql
-- Filter and select specific rows and/or columns
SELECT name, age
FROM self
WHERE age > 30

-- Use backticks (`) for column names with spaces
SELECT *
FROM self
WHERE `product id` = 7
```

#### Simple SQL Interface (`zQ`)

SELECT specific columns and apply WHERE conditions without writing full SQL:

- Choose which columns to include in results
- Specify WHERE clause for filtering
- Ideal for quick filtering and column selection

![SQL Interface](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/sql-simple.png)

### 22. Python Console

Use the built-in Python console for quick interactive transformations without leaving the TUI.

- Open/close console: `Space`
- Run shell commands: prefix with `!` (example: `!ls`)
- In console: `clear` or `cls` clears console output
- In console: `Esc` closes the console panel
- Available names: `df` (active DataFrame), `self` (active table), `app` (viewer app), `pl` (Polars)
- Assign a DataFrame or Series back to `df` to refresh the current table immediately

![Python Console](https://raw.githubusercontent.com/need47/dataframe-textual/refs/heads/main/screenshots/python-console.png)

### 23. Plotting

Plot commands open a plot modal. Most plots require numeric data columns; confusion matrices use string labels, and bar plots can use string category labels. Install the optional dependency with `pip install plotext` if plotting is unavailable.

- `pl`: Line plot. With one selected numeric column, row position is used for x; with two selected numeric columns, the first is x and the second is y. With no selection, the cursor column is plotted against row position.
- `ps`: Scatter plot with the same one-column or x/y selection behavior as line plots.
- `po`: Box plots for selected numeric columns, or the cursor column if none are selected.
- `pb`: Bar plot for selected numeric columns. When the first selected column is a string, it supplies category labels and the remaining selected columns are numeric series. Otherwise, selected numeric columns are plotted against row positions.
- `ph`: Histograms for selected numeric columns, or the cursor column if none are selected.
- `pc`: Confusion matrix from exactly two selected string columns. Select the actual/true-label column first and the predicted-label column second. Rows represent actual labels; columns represent predicted labels. Each cell shows the count for that label pair.

**Plot modal controls:**

- `q` / `Escape`: Closes the plot.
- `x` / `y`: Independently toggles the corresponding axis between linear (default) and logarithmic scales for applicable plot types. Logarithmic axes require strictly positive plotted coordinates, including baselines and cell edges.
- `o`: Toggles vertical/horizontal orientation for bar, box and histgram plots
- Bar plot: `s` toggles grouped/stacked bars, and `c` cycles data labels through none, counts, percentages, and counts plus percentages. Percentages are calculated within each series.
- Histogram: `#` sets the bin count (default `10`), and `n` toggles normalization of bin counts to proportions.
- Confusion matrix: `n` toggles between raw counts (default) and normalized percentages.

### 24. Directory & Archive Browsing

List a filesystem directory, ZIP archive, or TAR archive (including `.tar.gz`):

```bash
dv .
dv /path/to/data/
dv archive.zip
dv archive.tar.gz
```

Each listing shows **only immediate members**, not the entire directory tree. Directories appear first, followed by files; names within each group are sorted alphabetically, ignoring case. Hidden filesystem entries are included.

**Metadata columns:**

| Column            | Filesystem directory or folder inside a ZIP                                       | ZIP archive                              |
| ----------------- | --------------------------------------------------------------------------------- | ---------------------------------------- |
| `directory`       | Parent path relative to the initial listing root                                  | Parent path relative to the archive root |
| `filename`        | Member name                                                                       | Member name                              |
| `ext`             | File extension without the dot, `/` for folders, or empty for extensionless files | Same                                     |
| `size`            | Size in bytes reported by the filesystem or ZIP entry                             | Uncompressed size in bytes               |
| `compressed_size` | Not included                                                                      | Compressed size in bytes                 |
| `modtime`         | Modification timestamp                                                            | Not included; see `date_time`            |
| `date_time`       | Not included; see `modtime`                                                       | Modification timestamp stored in the ZIP |

**Navigation:**

- Listings use a **row cursor** by default. Move to a member and press **Enter** to open it in a new tab.
- To retry a CSV/TSV or other delimited file with mixed types or invalid UTF-8, select it and press **`z` then `Enter`**. This disables schema inference (reading columns as strings) and uses `utf8-lossy` encoding, which replaces invalid UTF-8 sequences. These parsing options apply to delimited files, not all supported formats.
- Folders open another immediate-member listing, so you can explore one level at a time.
- ZIP members that are themselves ZIP archives open as navigable listings too.
- TAR folders and nested ZIP/TAR archives are navigable with **Enter** too. Files are read in memory, not extracted to disk; special TAR members such as symbolic links cannot be opened.
- Regular files open as data tables only when their extension identifies a supported format. Unsupported files and loading failures are reported in the status bar.

## Handling Loading Errors

Most loading failures come from malformed CSV/TSV input, quoting issues, or mixed column types. When this happens, the application prints a hint with a suggested retry option.

**Common fixes:**

- Use `-Q` if quote characters are mismatched, improperly escaped, or should be ignored entirely
- Use `-T` when rows contain more fields than expected and you want to truncate ragged lines
- Use `-L` to increase the number of rows used for schema inference when early rows do not represent the full column types
- Use `-I` to disable type inference and read CSV/TSV values as strings
- Check the delimiter and format options if the input appears empty or unreadable
- Use `-E` as a last resort to ignore recoverable parsing errors

**Typical cases:**

**Malformed CSV or broken quoting**:

- Symptom: errors mentioning malformed CSV, mismatched quotes, or improperly escaped fields
- Try: `-Q` to disable quoting or choose a different quote character

**Ragged lines or inconsistent field counts**:

- Symptom: errors saying the input has more fields than defined in the schema
- Try: `-T` to truncate ragged lines

**Mixed data types in one column**:

- Symptom: errors saying a value could not be parsed as an integer, float, or other inferred type at a specific column
- Try: `-L` first, then `-I` if the column is genuinely mixed. For a file selected in a directory or archive listing, use `z` then `Enter` to open it without schema inference.

**No data could be loaded**:

- Symptom: errors indicating that no data was available to load
- Check: whether the file is empty, the format is correct, and the delimiter matches the input

**Fallback option**:

- If none of the above helps and the file is mostly usable, retry with `-E` to ignore parsing errors

**Examples:**

```bash
# Disable quote handling when CSV quoting is broken
dv bad.csv -Q

# Truncate ragged lines
dv messy.tsv -T

# Increase schema inference depth
dv mixed_types.csv -L 1000

# Disable type inference entirely
dv mixed_types.csv -I

# Ignore recoverable parsing errors
dv partially_broken.csv -E
```

## Dependencies

- **polars**: Fast DataFrame library for data loading/processing
- **textual**: Terminal UI framework
- **fastexcel**: Read Excel files
- **xlsxwriter**: Write Excel files
- **plotext**: Render interactive terminal plots (optional)
- **vortex-data**: Read/Write Vortex files (optional)

## Requirements

- Python 3.13+
- POSIX-compatible terminal (macOS, Linux, WSL)
- Terminal supporting ANSI escape sequences and mouse events

## Acknowledgments

- Inspired by [VisiData](https://visidata.org/)
- Built with [Textual](https://textual.textualize.io/) and [Polars](https://www.pola.rs/)
