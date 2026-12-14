import requests
from bs4 import BeautifulSoup

# Website to scrape
url = "https://www.bbc.com/news"
headers = {"User-Agent": "Mozilla/5.0"}

# Step 1: Fetch the page
try:
    r = requests.get(url, headers=headers, timeout=10)
    print("Status code:", r.status_code)
except Exception as e:
    print("Something went wrong:", e)
    exit()

# Step 2: Parse the HTML and find all h2 tags
soup = BeautifulSoup(r.text, "html.parser")
tags = soup.find_all("h2")

# Step 3: Collect the headlines (skip empty and duplicate ones)
titles = []
for t in tags:
    text = t.text.strip()
    if text != "" and text not in titles:
        titles.append(text)

print("Total headlines found:", len(titles))

# Step 4: Save the headlines in a text file
f = open("headlines.txt", "w", encoding="utf-8")
count = 1
for title in titles:
    f.write(str(count) + ". " + title + "\n")
    count += 1
f.close()

print("Headlines saved to headlines.txt")