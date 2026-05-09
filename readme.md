# Movie Correlation Project

Exploring what factors most strongly influence a movie's gross revenue using Python.
The dataset contains **7,668 movies** spanning from **1980 to 2020**, sourced from Kaggle.

---

## Objective

Identify which movie features (budget, votes, genre, company, etc.) are most correlated
with gross revenue using statistical correlation analysis and data visualization.

---

## Dataset

- **Source:** [Movie Industry Dataset — Kaggle](https://www.kaggle.com/datasets/danielgrijalvas/movies)
- **Rows:** 7,668 movies
- **Columns:** 15 features

| Column | Description |
|--------|-------------|
| `name` | Movie title |
| `rating` | MPAA rating (G, PG, PG-13, R, etc.) |
| `genre` | Primary genre |
| `released` | Full release date and country |
| `year_released` | Extracted release year |
| `score` | IMDb user score |
| `votes` | Number of IMDb user votes |
| `director` | Director name |
| `writer` | Writer name |
| `star` | Lead actor/actress |
| `country` | Country of production |
| `budget` | Production budget (USD) |
| `gross` | Gross revenue (USD) |
| `company` | Production company |
| `runtime` | Runtime in minutes |

---

## Tools & Libraries

- **Python 3**
- **Pandas** — data manipulation and cleaning
- **NumPy** — numerical operations
- **Matplotlib** — data visualization
- **Seaborn** — statistical visualizations

---

## Project Workflow

**1. Loading the Data**
Read the dataset and take an initial look at its structure.

**2. Exploring the Data**
Examined data types and identified missing values across all columns.

**3. Handling Missing Values**
Missing values were handled based on column type:
- `budget`, `gross` → Grouped median by genre + year
- `runtime`, `score`, `votes` → Grouped median by genre
- `rating` → Grouped mode by genre + year
- `writer`, `star`, `country`, `released`, `company` → Filled with 'Unknown'

**4. Data Cleaning**
- Converted numeric columns to correct data types
- Extracted release year from the `released` column into a new `year_released` column
- Sorted dataset by gross revenue in descending order
- Checked for duplicates — none found

**5. Visualizations**
- Scatter plot of budget vs gross revenue
- Regression plot to visually confirm correlation trend

**6. Correlation Analysis**
- Pearson correlation matrix for numeric features
- Converted string columns to numeric codes for full feature correlation
- Heatmaps to visualize correlation strength
- Filtered high correlation pairs (above 0.5)

---

## Key Findings

| Feature | Correlation with Gross | Interpretation |
|---------|----------------------|----------------|
| `budget` | High ✅ | More budget = more revenue |
| `votes` | High ✅ | Popular movies earn more |
| `company` | Low ❌ | Not a strong predictor |

**Budget and votes are the strongest predictors of a movie's gross revenue.**

---

## Files

```
movie-correlation-project/
│
├── movies.csv                        # Dataset
├── movie_correlation_project.ipynb   # Main notebook
├── movie_correlation_project.py      # Python script version
└── README.md                         # Project documentation
```

---

## How to Run

1. Clone the repository
```bash
git clone https://github.com/your-username/movie-correlation-project.git
```

2. Install dependencies
```bash
pip install pandas numpy matplotlib seaborn
```

3. Run the notebook
```bash
jupyter notebook movie_correlation_project.ipynb
```

Or run the script directly:
```bash
python movie_correlation_project.py
```