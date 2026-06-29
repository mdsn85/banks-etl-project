# ETL Pipeline – World's Largest Banks

A Python ETL project that extracts market capitalization data for the world's largest banks, transforms it into multiple currencies, and loads the processed data into both CSV and SQLite formats.

This project demonstrates core Data Engineering concepts including web scraping, data transformation, SQL databases, and logging.

## Features

- Extract data from a web page using BeautifulSoup
- Transform market capitalization from USD to GBP, EUR, and INR
- Save processed data to CSV and SQLite
- Execute SQL queries
- Log ETL execution with timestamps

## Tech Stack

- Python
- Pandas
- NumPy
- Requests
- BeautifulSoup
- SQLite3

## Project Structure

```text
banks-etl-project/
├── banks_project.py
├── exchange_rate.csv
├── requirements.txt
├── README.md
└── screenshots/
```

## Run

```bash
pip install -r requirements.txt
python banks_project.py
```

## Skills Demonstrated

- ETL Pipeline
- Web Scraping
- Data Transformation
- SQLite
- SQL Queries
- Python Automation
- Logging

## License

Developed for educational and portfolio purposes based on the IBM **Python Project for Data Engineering** course.