# STEP 1: Import libraries
import requests
from bs4 import BeautifulSoup
import csv

# STEP 2: Website URL
url = "http://quotes.toscrape.com/"

# STEP 3: Webpage fetching
response = requests.get(url)

# STEP 4: Parsing HTML
soup = BeautifulSoup(response.text, "html.parser")

# STEP 5: Finding all the quotes
quotes = soup.find_all("div", class_="quote")

# STEP 6: Making empty list for storing data
all_data = []

# STEP 7: Starting loop for each quote
for quote in quotes:
    text =  quote.find("span", class_="text").text
    author =  quote.find("small", class_="author").text

    tags = quote.find_all("a", class_="tag")
    tag_list = []
    for tag in tags:
        tag_list.append(tag.text)

    all_data.append([text, author, ",".join(tag_list)])

# STEP 8: Creating CSV file and saving the data
with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "Tags"])
    writer.writerows(all_data)

print("Data saved successfully in quotes.csv")








