# ============================================================
# Movie Correlation Project
# Analyzing correlations between movie features and gross revenue
# ============================================================

# ── 1. Import Libraries ──────────────────────────────────────
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt

plt.style.use('ggplot')
matplotlib.rcParams['figure.figsize'] = (12, 8)


# ── 2. Load Data ─────────────────────────────────────────────
df = pd.read_csv('movies.csv')
df.head()


# ── 3. Explore Data ──────────────────────────────────────────
df.dtypes
df.isnull().sum()


# ── 4. Handle Missing Values ─────────────────────────────────

# Grouped median for numeric columns
for col in ['budget', 'gross']:
    group_median = df.groupby(['genre', 'year'])[col].transform('median')
    global_median = df[col].median()
    df[col] = df[col].fillna(group_median).fillna(global_median)

for col in ['runtime', 'score', 'votes']:
    group_median = df.groupby('genre')[col].transform('median')
    global_median = df[col].median()
    df[col] = df[col].fillna(group_median).fillna(global_median)

# Grouped mode for categorical column
def fill_mode(series, fallback):
    m = series.mode()
    return m.iloc[0] if not m.empty else fallback

global_rating_mode = df['rating'].mode().iloc[0]
df['rating'] = df.groupby(['genre', 'year'])['rating'].transform(
    lambda x: x.fillna(fill_mode(x, global_rating_mode))
)

# Fill string identifiers with 'Unknown'
for col in ['writer', 'star', 'country', 'released', 'company']:
    df[col] = df[col].fillna('Unknown')


# ── 5. Data Cleaning ─────────────────────────────────────────

# Fix data types
df[['budget', 'gross', 'votes', 'runtime']] = (
    df[['budget', 'gross', 'votes', 'runtime']].round().astype('Int64')
)

# Extract correct release year from released column
df['year_released'] = df['released'].str.extract(r'(\d{4})').astype('Int64')
df['year_released'] = df['year_released'].fillna(df['year'])

# Drop original year column
df.drop('year', axis=1, inplace=True)

# Reposition year_released after released column
col_data = df.pop('year_released')
df.insert(4, 'year_released', col_data)

# Sort by gross revenue descending
df = df.sort_values(by='gross', ascending=False)

# Check duplicates
df[df.duplicated(subset=['name'], keep=False)][['name', 'year_released', 'director']].sort_values('name')
df.drop_duplicates(subset=['name', 'year_released', 'director', 'star', 'runtime'], inplace=True)


# ── 6. Visualizations ────────────────────────────────────────

# Scatter plot: Budget vs Gross
plt.scatter(x=df['budget'], y=df['gross'])
plt.title('Budget vs Gross Earnings')
plt.xlabel('Budget')
plt.ylabel('Gross Earnings')
plt.show()

# Regression plot: Budget vs Gross
sns.regplot(x='budget', y='gross', data=df,
            scatter_kws={'color': 'skyblue'},
            line_kws={'color': 'olive'})
plt.title('Budget vs Gross Earnings (Regression)')
plt.xlabel('Budget')
plt.ylabel('Gross Earnings')
plt.show()


# ── 7. Correlation Analysis ──────────────────────────────────

# Numeric correlation matrix
correlation_matrix = df.corr(method='pearson', numeric_only=True)

# Heatmap
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix For Numeric Features')
plt.xlabel('Movie Features')
plt.ylabel('Movie Features')
plt.show()

# Numerize string columns for full correlation matrix
df_numerized = df.copy()
string_cols = df_numerized.select_dtypes(include='string').columns
for col in string_cols:
    df_numerized[col] = df_numerized[col].astype('category').cat.codes

# Full correlation heatmap including all features
correlation_matrix_full = df_numerized.corr(method='pearson', numeric_only=True)
sns.heatmap(correlation_matrix_full, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix For All Features')
plt.xlabel('Movie Features')
plt.ylabel('Movie Features')
plt.show()

# Find highly correlated pairs (above 0.5)
corr_pairs = correlation_matrix_full.unstack()
sorted_pairs = corr_pairs.sort_values()
high_correlation = sorted_pairs[sorted_pairs > 0.5]
print(high_correlation)