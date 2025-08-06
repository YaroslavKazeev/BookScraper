"""
READ ME:
Classes: None
Functions: extract_row

DESCRIPTION:
This script scrapes book data from a website, stores it in a SQLite database, and retrieves highly rated books for display.

DESCRIPTION(extract_row):
`extract_row` is a function that extracts the name, URL, and rating of a book from a given HTML article element. 
It retrieves specific tags and attributes from the element to populate a dictionary with the relevant data.

PARAMETERS(extract_row):
- `article`: A BeautifulSoup object representing an HTML article element containing book information.

LIMITATIONS(extract_row):
- The function assumes that the `article` parameter always contains valid HTML with the expected structure. 
  If the structure changes, the function might fail to extract data correctly.
- The function does not handle network errors or exceptions that may occur during the scraping process.

STRUCTURES(extract_row):
- An if-statement checks if the `a_tag` and `img_tag` are present. If they are not, it sets the row's values to `None`.
- Another if-statement maps rating class names to numeric values (e.g., 'One' to 1).

OUTPUT(extract_row):
- Returns a dictionary with keys 'name', 'url', and 'rating'. If the required elements are not found, the values are set to `None`.

Modules:
- `requests`: Used for making HTTP requests to fetch the webpage content.
- `BeautifulSoup` from `bs4`: Used for parsing HTML content and extracting data.
- `time`: Used to add a delay between HTTP requests to avoid overwhelming the server.
- `pandas`: Used for data manipulation and analysis, specifically to create DataFrames.
- `sqlalchemy`: Used to connect to and interact with the SQLite database.
- `sqlite3`: Used to manage the SQLite database directly.

Limitations:
- The script is designed to work with a specific website structure. Any changes to the website's HTML structure may cause the script to fail.
- The script only scrapes one page (`page-1.html`). To scrape multiple pages, modify the range in the URL generation loop.
- The script does not handle HTTP errors or exceptions, which could lead to incomplete data extraction or script failure.
- The script does not implement advanced data cleaning or validation, which could result in incorrect or inconsistent data in the database.

STRUCTURES:
- A for-loop iterates over a range of page numbers to generate URLs for scraping.
- A for-loop iterates over the list of URLs to scrape data from each page.
- An if-statement within the `extract_row` function checks the existence of certain tags and processes them accordingly.
- If-statements map rating class names to numeric values.

OUTPUT:
- The extracted data is stored in a list of dictionaries, which is then converted to a Pandas DataFrame (`df`).
- The DataFrame is saved to a SQLite database table named 'book'.
- Highly rated books (rating greater than 4.5) are retrieved from the database and printed to the console.
"""

import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import sqlalchemy
import sqlite3
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Connect to SQLite database
conn = sqlite3.connect('df.db')
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS book;")
conn.close()

# Create SQLAlchemy engine
db_engine = sqlalchemy.create_engine('sqlite:///df.db')

# List of URLs to scrape
urls = []
for i in range(1, 2):
    page_num = i
    url = f'https://books.toscrape.com/catalogue/page-{page_num}.html'
    urls.append(url)

def extract_row(article):
    row = {}
    a_tag = article.find('a')
    img_tag = article.find('img')
    rate_tag = article.find('p')
    if a_tag and img_tag:
        row['name'] = img_tag['alt']
        row['url'] = a_tag['href']
        rating = rate_tag['class'][1]
        if rating == 'One':
            rating = 1
        elif rating == 'Two':
            rating = 2
        elif rating == 'Three':
            rating = 3
        elif rating == 'Four':
            rating = 4
        elif rating == 'Five':
            rating = 5
        row['rating'] = rating
    else:
        row['name'] = None
        row['url'] = None
        row['rating'] = None
    return row

data2 = []
# Scrape data from each URL
for url in urls:
    response = requests.get(url)
    time.sleep(1)  # Wait for 1 second between requests
    soup = BeautifulSoup(response.text, 'html.parser')
    div_elements = soup.find_all('article', class_="product_pod")
    data = [extract_row(div) for div in div_elements]
    data2.extend(data)

# Convert list of dictionaries to DataFrame
df = pd.DataFrame(data2)

# Save DataFrame to SQLite database
df.to_sql(name='book', con=db_engine, if_exists='append', index=False)

# Read data from SQLite database
ag = pd.read_sql('SELECT * FROM book WHERE rating > 4.5', con=db_engine)

# Print the retrieved data
print(ag.head())

# Close the database connection
db_engine.dispose()
