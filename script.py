import pandas as pd

# Load your full dataset
df = pd.read_csv('quotes.csv')

print("--- QUOTE SEARCH TOOL ---")
keyword = input("Enter a keyword to search for (e.g., life, love, world): ").strip().lower()

# Filter quotes containing the keyword (case-insensitive)
results = df[df['Quote'].str.lower().str.contains(keyword, na=False)]

print(f"\nFound {len(results)} quotes matching '{keyword}':\n")
for index, row in results.iterrows():
    print(f"• \"{row['Quote']}\" — {row['Author']} [Tags: {row['Tags']}]")