# Data Analysis

Data wrangling, cleaning, and exploratory data analysis using Pandas and NumPy.

## Contents

### Pandas
| File | Description |
|---|---|
| `aggregation.py` | Groupby and aggregation on employee salary data |
| `cleaning_panda.py` | Data cleaning techniques |
| `data_frame_exer.py` | DataFrame exercises |
| `import_panda.py` | Pandas import and usage basics |
| `messy_clean.py` | Cleaning messy datasets |
| `pandas_dataframe_concat.py` | Concatenating DataFrames |
| `pandas_series_basics.py` | Pandas Series operations |
| `pandas_series_operations.py` | Advanced Series filtering and indexing |
| `pandas_salary_groupby.py` | Salary aggregation by department |
| `pokemon_data_analysis.py` | Groupby analysis on Pokémon dataset |
| `pandas_json_read.py` | Reading JSON with Pandas |

### NumPy
`intro_numpy.py` · `numpy_basics.py` · `numppy.py` · `numpy_operations.py`

### EDA & Statistics
`univariate.py` · `flight_data_loading.py` · `customer_data_feature_check.py`

### Jupyter Notebooks
`eda.ipynb` · `iris_eda.ipynb` · `employee.ipynb` · `air.ipynb` · `flight.ipynb` · `housing-related` notebooks · and more

## Data Files (`data/`)
| File | Description |
|---|---|
| `customer_data.csv` | Customer age, salary, and purchase data |
| `Data_Train.xlsx` | Airline training dataset |
| `example.json` | Sample JSON (Spongebob character data) |
| `ecommerce_sessions.csv` | E-commerce session and spend data |

> **Note:** Scripts reference data files directly by filename. Run them from the `data-analysis/` directory
> or update paths to `data/<filename>`.

## Setup

```bash
uv sync
uv run python <script.py>
# For notebooks:
uv run jupyter lab
```

## Requirements

- Python 3.13
- See `pyproject.toml` for the full dependency list
