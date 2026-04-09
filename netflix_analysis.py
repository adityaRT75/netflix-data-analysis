import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("netflix_titles.csv")

print("\nData Preview:\n", df.head())

# Count Movies vs TV Shows
type_count = df['type'].value_counts()
print("\nContent Type:\n", type_count)

# Plot Movies vs TV Shows
type_count.plot(kind='bar')
plt.title("Movies vs TV Shows")
plt.show()

# Top 5 Genres
df['listed_in'] = df['listed_in'].str.split(', ')
genres = df.explode('listed_in')

top_genres = genres['listed_in'].value_counts().head(5)
print("\nTop Genres:\n", top_genres)

top_genres.plot(kind='bar')
plt.title("Top 5 Genres on Netflix")
plt.show()

# Content by Year
df['release_year'].value_counts().sort_index().plot()
plt.title("Content Released Over Years")
plt.show()