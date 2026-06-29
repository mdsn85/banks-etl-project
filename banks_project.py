# Code for ETL operations on bank market capitalization data

# Importing the required libraries
import requests
import sqlite3
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from datetime import datetime


def log_progress(message):
    ''' This function logs the mentioned message of a given stage of the
    code execution to a log file. Function returns nothing'''

    # Get the current timestamp
    timestamp_format = "%Y-%m-%d %H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)

    # Open the log file in append mode and write the log message
    with open(log_file, "a") as file:
        file.write(timestamp + " : " + message + "\n")


def extract(url, table_attribs):
    ''' This function aims to extract the required
    information from the website and save it to a data frame. The
    function returns the data frame for further processing. '''
    # Create an empty DataFrame with the required column names
    df = pd.DataFrame(columns=table_attribs)
    # Get the webpage content from the URL
    html_page = requests.get(url).text
    # Parse the HTML content using BeautifulSoup
    data = BeautifulSoup(html_page, "html.parser")
    # Find all tables in the webpage
    tables = data.find_all("tbody")
    # Get all rows from the required table
    rows = tables[0].find_all("tr")
    # Loop through each row and extract bank name and market capitalization
    for row in rows:
        cols = row.find_all("td")

        if len(cols) != 0:
            bank_name = cols[1].find_all("a")[1]["title"]
            market_cap = cols[2].contents[0][:-1]

            data_dict = {
                "Name": bank_name,
                "MC_USD_Billion": float(market_cap)
            }

            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)
    return df


def transform(df, csv_path):
    ''' This function accesses the CSV file for exchange rate
    information, and adds three columns to the data frame, each
    containing the transformed version of Market Cap column to
    respective currencies'''

    # Read the exchange rate CSV file
    exchange_rate_df = pd.read_csv(csv_path)

    # Convert the exchange rate DataFrame to a dictionary
    exchange_rate = exchange_rate_df.set_index("Currency").to_dict()["Rate"]

    # Ensure exchange rates are always float values
    gbp_rate = float(exchange_rate["GBP"])
    eur_rate = float(exchange_rate["EUR"])
    inr_rate = float(exchange_rate["INR"])

    # Add market capitalization columns in GBP, EUR, and INR
    df["MC_GBP_Billion"] = [np.round(x * gbp_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_EUR_Billion"] = [np.round(x * eur_rate, 2) for x in df["MC_USD_Billion"]]
    df["MC_INR_Billion"] = [np.round(x * inr_rate, 2) for x in df["MC_USD_Billion"]]

    return df


def load_to_csv(df, output_path):
    ''' This function saves the final data frame as a CSV file in
    the provided path. Function returns nothing.'''
    df.to_csv(output_path, index=False)



def load_to_db(df, sql_connection, table_name):
    ''' This function saves the final data frame to a database
    table with the provided name. Function returns nothing.'''
    # Save the DataFrame to the SQLite database table
    df.to_sql(table_name, sql_connection, if_exists="replace", index=False)



def run_query(query_statement, sql_connection):
    ''' This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. '''
    # Print the SQL query statement
    print(query_statement)

    # Execute the query and store the result in a DataFrame
    query_output = pd.read_sql(query_statement, sql_connection)

    # Print the query output
    print(query_output)

# Initializing known variables
url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
csv_path = "./exchange_rate.csv"
table_attribs = ["Name", "MC_USD_Billion"]
output_path = "./Largest_banks_data.csv"
db_name = "Banks.db"
table_name = "Largest_banks"
log_file = "code_log.txt"

# Log the completion of preliminaries
log_progress("Preliminaries complete. Initiating ETL process")

# Call the extract function
df = extract(url, table_attribs)
# print(df)

# Log the completion of data extraction
log_progress("Data extraction complete. Initiating Transformation process")

# Call the transform function and print the transformed DataFrame
df = transform(df, csv_path)
print(df)

# Print the market capitalization of the 5th largest bank in billion EUR
print(df["MC_EUR_Billion"][4])

# Log the completion of data transformation
log_progress("Data transformation complete. Initiating Loading process")

# Load the transformed DataFrame to a CSV file
load_to_csv(df, output_path)

# Log the completion of CSV loading
log_progress("Data saved to CSV file")

# Create a connection to the SQLite database
sql_connection = sqlite3.connect(db_name)

# Log the SQLite connection initiation
log_progress("SQL Connection initiated")

# Load the transformed DataFrame to the database
load_to_db(df, sql_connection, table_name)

# Log the completion of database loading
log_progress("Data loaded to Database as a table, Executing queries")


# Run SQL query to print the entire table
query_statement = "SELECT * FROM Largest_banks"
run_query(query_statement, sql_connection)
# Close the SQLite database connection

# Run SQL query to print the average market capitalization in GBP
query_statement = "SELECT AVG(MC_GBP_Billion) FROM Largest_banks"
run_query(query_statement, sql_connection)
# Close the SQLite database connection

# Run SQL query to print only the names of the top 5 banks
query_statement = "SELECT Name FROM Largest_banks LIMIT 5"
run_query(query_statement, sql_connection)

sql_connection.close()
# Log the completion of the process
log_progress("Process Complete")