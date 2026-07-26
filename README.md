# 🎬 Netflix Data Visualization — Pandas & Matplotlib

A Python-based data analysis and visualization project that explores Netflix movies and TV shows using **Pandas** and **Matplotlib**.

The project focuses on data cleaning, exploratory data analysis (EDA), and visualization to understand Netflix content by **type, rating, movie duration, release year, and country**.

---

# 📌 Project Overview

This project uses a Netflix titles dataset containing information about movies and TV shows available on Netflix.

The dataset was cleaned and analyzed using Pandas, and multiple visualizations were created using Matplotlib to identify patterns and trends in the data.

### Main Objectives

- Clean and prepare the Netflix dataset
- Analyze Movies vs TV Shows
- Explore Netflix rating distribution
- Analyze movie durations
- Study content release trends over the years
- Identify countries with the most Netflix content
- Compare Movies and TV Shows released over time
- Practice Exploratory Data Analysis (EDA) and data visualization

---

## 🛠️ Technologies Used

- 🐍 **Python**
- 🐼 **Pandas**
- 📊 **Matplotlib**

---

## 📂 Dataset

The dataset contains information about Netflix movies and TV shows, including:

- `show_id`
- `type`
- `title`
- `director`
- `cast`
- `country`
- `date_added`
- `release_year`
- `rating`
- `duration`
- `listed_in`
- `description`

The dataset is stored in:

```text
netflix_titles.csv
```

---

# 📊 Visualizations

## 1. 🎬 Movies vs TV Shows

A bar chart was created to compare the number of Movies and TV Shows in the Netflix dataset.

![Movies vs TV Shows](netflix_content_type_distribution.png)

### Insight

- Movies make up a larger portion of the dataset than TV Shows.
- This shows that movies are the dominant content type in the analyzed Netflix catalog.

---

## 2. ⭐ Netflix Rating Distribution

A pie chart was created to analyze the distribution of different Netflix content ratings.

![Netflix Rating Distribution](netflix_rating_distribution.png)

### Insight

- TV-MA is one of the most common ratings in the dataset.
- TV-14, R, and TV-PG are also major rating categories.
- The dataset contains a significant amount of mature and teen-oriented content.

---

## 3. ⏱️ Movie Duration Distribution

A histogram was used to analyze the distribution of movie durations in minutes.

![Movie Duration Distribution](netflix_movie_duration_distribution.png)

### Insight

- Most movies fall within a typical feature-film duration range.
- Very short and extremely long movies are less common.
- The histogram provides a clear view of the overall distribution of movie runtimes.

---

## 4. 📅 Netflix Content Released Over the Years

A scatter plot was created to examine how the number of Netflix titles changes across release years.

![Netflix Releases Over Years](netflix_release_year_distribution_scatter.png)

### Insight

- The dataset contains a large concentration of titles from recent release years.
- Netflix content has grown significantly in the more recent years represented in the dataset.
- The scatter plot makes the overall release-year pattern easier to observe.

---

## 5. 🌎 Top 10 Countries with the Most Netflix Content

A horizontal bar chart was used to identify the top 10 countries with the highest number of titles.

![Top 10 Countries](netflix_top_countries_distribution.png)

### Insight

- The United States has the largest amount of content in the analyzed dataset.
- Several other countries also contribute significantly to Netflix's catalog.
- Netflix has a diverse international content library.

---

## 6. 📈 Movies vs TV Shows Released Over the Years

A line chart was created to compare Movies and TV Shows across different release years.

![Movies vs TV Shows Over Years](netflix_content_by_year.png)

### Insight

- Movies generally outnumber TV Shows across the release years analyzed.
- Both Movies and TV Shows show stronger representation in more recent years.
- The line chart helps compare the release trends of the two content types over time.

---

# 🔍 Key Project Insights

Based on the visual analysis, the project highlights several important patterns:

### 🎬 Movies dominate the catalog

The dataset contains considerably more **Movies than TV Shows**, making movies the dominant content type.

### ⭐ TV-MA is a major rating category

TV-MA represents one of the largest rating categories, followed by other major ratings such as TV-14 and R.

### ⏱️ Most movies have moderate runtimes

The movie-duration distribution shows that most titles fall within a typical feature-film runtime range.

### 📈 Recent years contain more Netflix titles

The dataset has a strong concentration of content from recent release years, indicating substantial growth in the number of titles represented.

### 🌎 The United States is a major content contributor

The United States has the highest number of titles among the countries represented in the dataset.

### 📺 Movies generally outnumber TV Shows

The year-by-year comparison shows that Movies generally have a higher number of titles than TV Shows.

---

# 🧹 Data Cleaning

Before performing the analysis, missing values were removed from important columns:

```python
df = df.dropna(
    subset=['type', 'release_year', 'country', 'rating', 'duration']
)
```

Movie duration values were also converted from text into numerical values.

For example:

```text
"90 min" → 90
```

This allowed movie durations to be analyzed using a histogram.

---

# 🐼 Pandas Techniques Used

The project demonstrates several important Pandas operations:

```python
df.head()
df.dropna()
df.value_counts()
df.sort_index()
df.groupby()
df.unstack()
df[df['type'] == 'Movie']
df['duration'].str.replace()
df.astype()
```

These techniques were used for:

- Data inspection
- Missing-value handling
- Filtering
- Counting categories
- Grouping data
- Sorting
- String manipulation
- Data type conversion

---

# 📊 Matplotlib Visualizations Used

The project demonstrates the following visualization techniques:

| Visualization | Purpose |
|---|---|
| Bar Chart | Compare Movies and TV Shows |
| Pie Chart | Analyze rating distribution |
| Histogram | Analyze movie durations |
| Scatter Plot | Analyze release-year distribution |
| Horizontal Bar Chart | Compare top countries |
| Line Chart | Compare Movies and TV Shows over time |

---

# 📁 Project Structure

```text
Netflix-Data-Visualization-Pandas_-_Matplotlib/
│
├── data.py
├── netflix_titles.csv
│
├── netflix_content_type_distribution.png
├── netflix_rating_distribution.png
├── netflix_movie_duration_distribution.png
├── netflix_release_year_distribution_scatter.png
├── netflix_top_countries_distribution.png
├── netflix_content_by_year.png
│
└── README.md
```

---

# 🚀 How to Run the Project

## 1. Clone the repository

```bash
git clone https://github.com/ZEESHANSIDDIQUIgit/Netflix-Data-Visualization-Pandas_-_Matplotlib.git
```

## 2. Navigate to the project directory

```bash
cd Netflix-Data-Visualization-Pandas_-_Matplotlib
```

## 3. Install the required libraries

```bash
pip install pandas matplotlib
```

## 4. Run the Python script

```bash
python data.py
```

The visualizations will be displayed and saved as PNG files.

---

# 🎯 Learning Objectives

Through this project, I practiced:

- Python programming
- Pandas
- Matplotlib
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Categorical data analysis
- Numerical data analysis
- Data Visualization
- Data Interpretation
- Grouping and aggregation

---

# 🔮 Future Improvements

Possible improvements for this project include:

- Add **Seaborn** visualizations
- Add interactive visualizations using **Plotly**
- Analyze Netflix genres
- Analyze directors and actors
- Analyze content added to Netflix over time
- Compare Movies and TV Shows by country
- Analyze ratings by content type
- Build an interactive **Power BI** dashboard
- Perform more advanced Exploratory Data Analysis

---

# 👨‍💻 Author

**Zeeshan Siddiqui**

Computer Science Student | Python | Data Analysis | Data Visualization | AI/ML

---

⭐ If you find this project useful, feel free to star the repository!
