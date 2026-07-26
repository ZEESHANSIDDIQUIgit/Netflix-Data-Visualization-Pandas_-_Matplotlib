import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv('netflix_titles.csv')
print(df.head())

#clean data
#HOW MANY MOVIES AND TV SHOWS ARE THERE ON NETFLIX?
df=df.dropna(subset=['type', 'release_year', 'country','rating','duration'])

type_counts=df['type'].value_counts()
plt.figure(figsize=(8,6))
plt.bar(type_counts.index, type_counts.values,color=['skyblue','orange'])
plt.title('Number of Movies and TV Shows on Netflix')
plt.xlabel('Content Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('netflix_content_type_distribution.png')
plt.show()

#WHAT IS THE DISTRIBUTION OF RATINGS ON NETFLIX?
rating_counts=df['rating'].value_counts()
plt.figure(figsize=(12,10))
plt.pie(rating_counts.values, labels=rating_counts.index, autopct='%1.1f%%',startangle=90,pctdistance=0.70,
labeldistance=1.15, textprops={'fontsize': 9})
plt.title('Distribution of Ratings on Netflix')
plt.tight_layout()
plt.savefig('netflix_rating_distribution.png')
plt.show()


#WHAT IS THE DISTRIBUTION OF MOVIE DURATIONS ON NETFLIX?
movie_df=df[df['type']=='Movie']
movie_df['duration_int'] = movie_df['duration'].str.replace(' min','').astype(int)
plt.figure(figsize=(12,6))
plt.hist(movie_df['duration_int'], bins=30, color='yellow', edgecolor='black')
plt.title('Distribution of Movie Durations on Netflix')
plt.xlabel('Duration (minutes)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('netflix_movie_duration_distribution.png')
plt.show()

#HOW THE NUMBER OF MOVIES AND TV SHOWS RELEASED ON NETFLIX HAS CHANGED OVER YEARS?
release_counts=df['release_year'].value_counts().sort_index()
plt.figure(figsize=(12,6))
plt.scatter(release_counts.index, release_counts.values,color='green')
plt.title('Number of Movies and TV Shows Released on Netflix Over Years')
plt.xlabel('Release Year')
plt.ylabel('Number of Movies and TV Shows')
plt.tight_layout()
plt.savefig('netflix_release_year_distribution_scatter.png')
plt.show()


#TOP 10 COUNTRIES WITH THE MOST CONTENT ON NETFLIX
country_counts=df['country'].value_counts().head(10)
plt.figure(figsize=(12,6))
plt.barh(country_counts.index, country_counts.values, color='purple')
plt.title('Top 10 Countries with the Most Content on Netflix')
plt.xlabel('Number of Movies and TV Shows')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('netflix_top_countries_distribution.png')
plt.show()

#Content by year and type
# CONTENT BY YEAR AND TYPE
content_by_year = df.groupby('release_year')['type'].value_counts().unstack().fillna(0)

fig, ax = plt.subplots(figsize=(12, 6))

# Movies
ax.plot(
    content_by_year.index,
    content_by_year['Movie'],
    label='Movies',
    color='red'
)

# TV Shows
ax.plot(
    content_by_year.index,
    content_by_year['TV Show'],
    label='TV Shows',
    color='orange'
)

ax.set_title('Movies and TV Shows Released Over Years')
ax.set_xlabel('Release Year')
ax.set_ylabel('Number of Titles')
ax.legend()

plt.tight_layout()
plt.savefig('netflix_content_by_year.png')
plt.show()