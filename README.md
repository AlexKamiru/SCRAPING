# Web Scraping

This project demonstrates web scraping using python and Beautifulsoup.

## Scrapers Included

### 1. Projected Data Explosion Table
Scrapes the projected global data generation statistics from:

(https://explodingtopics.com/blog/data-generated-per-day)

Extracted columns:
- Year
- Data Generated
- Change Over Previous Year
- Change Over Previous Year (%)

Output file:
[text](data/data_generated_2026-03-12.csv)


### 2. Netflix Original Films
Scrapes Netflix original films released since 2025 from Wikipedia.

https://en.wikipedia.org/wiki/List_of_Netflix_original_films_(since_2025)

Extracted columns:
- Title
- Release Date
- Genre
- Language
- Notes

Output file:
[text](data/netflix_films_2026-03-12.csv)


## Technologies Used

- Python
- Requests
- BeautifulSoup
- CSV module

## Installation

Install dependencies:
pip install -r requirements.txt


## Run the scraper
py scraper.py

CSV files will be generated in the project folder.

