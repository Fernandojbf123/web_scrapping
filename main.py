import pandas as pd
import requests
from bs4 import BeautifulSoup
import re

url = "https://practicum-content.s3.us-west-1.amazonaws.com/data-analyst-eng/moved_chicago_weather_2017.html"

req = requests.get(url)
soup = BeautifulSoup(req.text,"html.parser")

table = soup.find('table', attrs={"id": "weather_records"})

rows = table.find_all('tr')

colnames = []
date = []
temperature = []
description = []


for row in rows[1:]:
    cells = row.find_all('td')
    date.append(cells[0].text.strip())
    temperature.append(cells[1].text.strip())
    description.append(cells[2].text.strip())

cols = rows[0].find_all('th')
for col in cols:
    colnames.append(col.text.strip())

weather_records = pd.DataFrame({
    colnames[0]:date,
    colnames[1]:temperature,
    colnames[2]:description
})

print(weather_records)