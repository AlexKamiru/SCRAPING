# --- Import libraries ---
import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime



# =========================================================
# SCRAPER 1: Projected Data Explosion Table
# =========================================================
# --- STEP 3: Define target URL ---
url = "https://explodingtopics.com/blog/data-generated-per-day"
headers = {"User-Agent": "Mozilla/5.0"}

# --- STEP 4: Fetch and parse HTML ---
response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# --- STEP 5: Extract the projected data explosion table ---
data_rows = []

table = soup.find("table")

for row in table.find_all("tr")[1:]:  # skip header row
    cols = row.find_all("td")

    year = cols[0].get_text(strip=True) if len(cols) > 0 else ""
    data_generated = cols[1].get_text(strip=True) if len(cols) > 1 else ""
    change_absolute = cols[2].get_text(strip=True) if len(cols) > 2 else ""
    change_percent = cols[3].get_text(strip=True) if len(cols) > 3 else ""

    data_rows.append({
        "Year": year,
        "Data Generated": data_generated,
        "Change Over Previous Year": change_absolute,
        "Change Over Previous Year (%)": change_percent
    })

# --- STEP 6: Save scraped data to CSV ---
today = datetime.now().strftime("%Y-%m-%d")

with open(f"data_generated_{today}", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "Year",
            "Data Generated",
            "Change Over Previous Year",
            "Change Over Previous Year (%)"
        ]
    )

    writer.writeheader()
    writer.writerows(data_rows)

print("Projected data table saved")



# =========================================================
# SCRAPER 2: Netflix Films
# =========================================================

# --- STEP 3: Define target URL to be scraped ---
url = "https://en.wikipedia.org/wiki/List_of_Netflix_original_films_(since_2025)"
headers = {"User-Agent": "Mozilla/5.0"}

# --- STEP 4: Fetch and parse HTML ---
response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# --- STEP 5: Extract data (5 columns) ---
films = []

tables = soup.find_all("table", {"class": "wikitable"})

for table in tables:
    for row in table.find_all("tr")[1:]:  # Skip header row
        cols = row.find_all("td")

        if len(cols) == 0:
            continue

        title = cols[0].get_text(strip=True) if len(cols) > 0 else ""
        release_date = cols[1].get_text(strip=True) if len(cols) > 1 else ""
        genre = cols[2].get_text(strip=True) if len(cols) > 2 else ""
        language = cols[3].get_text(strip=True) if len(cols) > 3 else ""
        notes = cols[4].get_text(strip=True) if len(cols) > 4 else ""

        films.append({
            "Title": title,
            "Release Date": release_date,
            "Genre": genre,
            "Language": language,
            "Notes": notes
        })

# --- STEP 6: Save to CSV in Google Drive ---

with open(f"netflix_films_{today}.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["Title", "Release Date", "Genre", "Language", "Notes"]
    )

    writer.writeheader()
    writer.writerows(films)

print(f"Netflix Film Data Saved.")