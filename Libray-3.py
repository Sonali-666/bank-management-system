import requests
from bs4 import BeautifulSoup
url =' https://www.geeksforgeeks.org/python/python-programming-language-tutorial/'
response = requests.get(url)
print(response.status_code)

soup = BeautifulSoup(response.content,'html.parser')
headings = soup.find_all('h2')
for i, heading in enumerate(headings, start=1):
    print(f"{i}. {heading.text.strip()}")
