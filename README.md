# 🏘️ Real Estate Market Analysis Pipeline (Bulgaria 2026)

An end-to-end Data Analytics project that automates the collection, cleaning, storage, and visualization of real estate market data for **Sofia** and **Plovdiv**.

The solution scrapes property listings from *imot.bg*, processes the raw HTML into structured data, stores it in a relational database (SQLite) and CSV, and visualizes trends via an interactive Power BI dashboard.

![Power BI Dashboard Screenshot](dashboard_screenshot.png)


## 🎯 Project Goals
* **Automate Data Collection:** Eliminate manual searching by scraping thousands of listings across multiple districts using Python.
* **Identify Market Trends:** Analyze price-per-square-meter distribution, room types, and regional differences.
* **Investment Analysis:** Filter and find undervalued properties ("steals") in major Bulgarian cities.

## ⚙️ Architecture & Tech Stack

The project follows a classic **ETL (Extract, Transform, Load)** pipeline:

1.  **Extract (Scraper):** Python (`BeautifulSoup`, `Requests`)
2.  **Transform (Cleaning):** Python (`Pandas`)
3.  **Load (Storage):** SQLite Database and CSV
4.  **Visualize:** Microsoft Power BI

| Component | Technology Used | Description |
| :--- | :--- | :--- |
| **Scraping** | `BeautifulSoup4`, `Requests` | Handles pagination, dynamic URL parameters, and HTML parsing with `windows-1251` encoding. |
| **Logic** | `Python 3.10+` | Implements anti-bot delays (`time`) and nested loops for scraping multiple regions. |
| **Data Eng** | `Pandas`, `SQLite3` | Data cleaning, type conversion, and merging datasets into a SQL warehouse. |
| **Viz** | `Power BI` | Interactive dashboard with Bar Charts, Slicers and Cards. |

## 🚀 Key Features (Code Highlights)

### 1. Smart Pagination Handling (`scraper.py`)
The script dynamically detects the number of pages for each neighborhood by locating the page select bar and getting the last element.

### 2. Robust Data Cleaning
Raw data from the web is messy. The pipeline automatically:
* **Filters Invalid Prices:** Removes "Price on Request" listings or non-numeric values.
* **Text Parsing:** Extracts pure integer values for `Price` and `Area` from mixed text strings.
* **Location Splitting:** Separates raw location strings into distinct `City`,`Region` and `Type` columns.

### 3. Database Integration (`to_sql.py`)
Merges distinct CSV datasets (Sofia & Plovdiv) into a unified SQLite database for scalable analysis.
```python
# Concatenating datasets and exporting to SQLite
df_all = pd.concat([df_sofia, df_plovdiv], ignore_index=True)
df_all.to_sql('all_properties', conn, if_exists='replace', index=False)

📂 Project Structure

├── scraper.py          # Main script: Scrapes data and saves to CSV
├── to_sql.py           # ETL script: Merges CSVs and loads into SQLite DB
├── imoti_sofia.csv     # Raw dataset for Sofia
├── imoti_plovdiv.csv   # Raw dataset for Plovdiv
├── imotiSofia.db       # Final SQLite Database
├── Dashboard.pbix      # Power BI Visualization file
├── sofia.txt           # Links for the properties from Sofia
├── plovdiv.txt         # Links for the properties from Plovidv
└── README.md           # Project Documentation

📊 Dashboard Insights
Key findings from the analysis:

Most Expensive Area: Докторски Паметник  (~6.07 K €/sq.m).

Market Volume: Scraped and analyzed over 34 500 unique property listings.

💻 How to Run This Project
Clone the Repository

git clone [https://github.com/ilkata872/real-estate-scraper.git](https://github.com/ilkata872/real-estate-scraper.git)

Install Dependencies

pip install pandas requests beautifulsoup4

Step 1: Run the Scraper To gather the latest data from the web:

python scraper.py #Note: You have to change the links as in the plovdiv.txt and sofia.txt files in the scraper url_list

Step 2: Load to Database To merge files and save to SQLite:

python to_sql.py

Step 3: View Analytics Open Dashboard.pbix in Power BI Desktop and hit Refresh.

🔮 Future Improvements
Automated Scheduling: Run the scraper daily via GitHub Actions.

Email Alerts: Send notifications when a property drops 10% below market average.

Advanced NLP: Parse description text to detect features like "Garage", "Furnished", or "Renovated".

Created as a Data Analytics Portfolio Project by Ilian Penkov. License: MIT