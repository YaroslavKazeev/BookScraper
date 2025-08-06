# Book Scraper

A Python web scraping script that extracts book data from [Books to Scrape](https://books.toscrape.com/), stores it in a SQLite database, and retrieves highly rated books.

## Description

This script performs the following operations:

- **Web Scraping**: Extracts book data from HTML pages using BeautifulSoup
- **Data Processing**: Converts scraped data to pandas DataFrames
- **Database Storage**: Stores data in SQLite database for persistence
- **Rating Filtering**: Retrieves highly rated books (rating > 4.5)
- **Rate Limiting**: Includes delays between requests to be respectful to the server

## Dependencies

The following Python packages are required:

- `requests` - For making HTTP requests
- `beautifulsoup4` - For parsing HTML content
- `pandas` - For data manipulation and analysis
- `sqlalchemy` - For database operations
- `sqlite3` - For SQLite database management (built-in)
