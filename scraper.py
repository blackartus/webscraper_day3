import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

url = 'https://quotes.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# lista fikcyjnych profili
profiles = []

keywords = re.compile(r"\b(Harry|litigation|trial|dispute|resolution|inspirational)\b", re.IGNORECASE)

for q in soup.find_all("div", class_="quote"):
	text = q.find("span", class_='text').get_text(strip=True)
	author = q.find('small', class_='author').get_text(strip=True)

	# symulacja filtrowania po keywords
	if keywords.search(text):
		profiles.append({"author":author, "quote":text})


df = pd.DataFrame(profiles)
df.to_csv('filtered_profiles.csv', index=False, encoding='utf-8')
print('zapisano filtered_profiles.csv')
