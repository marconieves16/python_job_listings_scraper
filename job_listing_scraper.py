'''
Extract the following fields for each job posting:
    Job title
    Company name
    Location
    Job detail page URL
    Store the results in a CSV file
    Use clean, readable Python code
    Handle simple edge cases (e.g., missing fields)

Technologies to Use
    Python
    Requests – to fetch the webpage
    Beautiful Soup (bs4) – to parse and navigate HTML
    CSV module – to save job listings
'''

# Imports
import requests
import pandas as pd
from bs4 import BeautifulSoup
import os

url = 'https://realpython.github.io/fake-jobs/' # Fake job website
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = [] # Empty list
jobs = soup.find_all("div", class_="column is-half") 

for element in jobs:
  job = element.find("h2", class_="title is-5").text.strip().title()
  company = element.find("h3", class_="subtitle is-6 company").text.strip().title()
  location = element.find("p", class_="location").text.strip().title()
  job_link = element.find("a", class_="card-footer-item", string="Apply", href=True)["href"].strip()

  data.append([job, company, location, job_link])

df = pd.DataFrame(data, columns=["Job", "Company", "Location", "Url"])

# Saving data to local directory data.csv
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "data.csv")
df.to_csv(file_path, index=False)