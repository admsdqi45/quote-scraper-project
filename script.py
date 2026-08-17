import pandas as pd
import matplotlib.pyplot as plt

# Load your scraped data
df = pd.read_csv('quotes.csv')

print("--- QUOTES DATASET ANALYSIS ---\n")

# 1. Total number of quotes
total_quotes = len(df)
print(f"Total Quotes: {total_quotes}")

# 2. Number of unique authors
unique_authors = df['Author'].nunique()
print(f"Unique Authors: {unique_authors}")

# 3. Top authors with the most quotes
top_authors = df['Author'].value_counts().head(5)
print("\nTop Authors:")
print(top_authors)

# 4. Generate and save a chart visualization
plt.figure(figsize=(8, 5))
top_authors.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Top 5 Authors by Number of Quotes', fontsize=14)
plt.xlabel('Author', fontsize=12)
plt.ylabel('Number of Quotes', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# Save the chart as an image file
plt.savefig('top_authors.png')
print("\nChart successfully generated and saved as top_authors.png!")