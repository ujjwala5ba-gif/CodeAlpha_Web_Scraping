# Web Scraping — Books Dataset

## Project Overview

This project demonstrates web scraping using Python and BeautifulSoup.

Data was collected from the Books to Scrape website and stored in a CSV file for further analysis.

## Objectives

- Extract data from a public webpage
- Understand HTML structure
- Use BeautifulSoup to locate required information
- Collect book details from multiple pages
- Create a structured CSV dataset

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- Jupyter/VS Code

## Data Collected

The scraper collects:

- Book Title
- Price
- Rating
- Availability

## Scraping Process

1. Send a request to the website using Requests.
2. Parse the webpage using BeautifulSoup.
3. Locate book information from the HTML structure.
4. Extract the required fields.
5. Repeat the process across multiple pages.
6. Store the collected data in a Pandas DataFrame.
7. Save the final dataset as `books_data.csv`.

## Output

The project generates:

`books_data.csv`

The dataset contains the scraped book information from the website.

## Project Files

- `web_scraping.py` — Python web scraping program
- `books_data.csv` — Scraped dataset
- `README.md` — Project documentation

## Conclusion

This project provided practical experience in extracting structured information from webpages using Python, Requests, BeautifulSoup, and Pandas.

The collected information was converted into a structured CSV dataset that can be used for further analysis.