import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

# Loop through pages 1 to 3
for page in range(1, 4):
    url = f"http://quotes.toscrape.com/page/{page}/"
    print(f"Scraping page {page}...")
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    quote_elements = soup.find_all('div', class_='quote')
    
    for element in quote_elements:
        text = element.find('span', class_='text').text
        author = element.find('small', class_='author').text
        
        # Extract tags for each quote
        tag_elements = element.find_all('a', class_='tag')
        tags = [tag.text for tag in tag_elements]
        tag_string = ", ".join(tags) # Join multiple tags into a single string
        
        data.append({'Quote': text, 'Author': author, 'Tags': tag_string})

# Create a DataFrame and export to CSV
df = pd.DataFrame(data)
df.to_csv('quotes.csv', index=False)

print(f"\nSuccessfully scraped {len(df)} quotes with tags and saved to quotes.csv!")
print(df.head())