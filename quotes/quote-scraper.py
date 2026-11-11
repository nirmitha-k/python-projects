#fetch web page -> parse html and locate elements -> extract clean text -> handle pagination -> save to csv
#Beautiful Soup is a library that makes it easy to scrape information from web pages

import requests
from bs4 import BeautifulSoup
import csv

quotes_data = []
base_url = "https://quotes.toscrape.com/"

while True:
    print(f"Scraping : {base_url}")
    response = requests.get(base_url)           #sends req to specific url

    if response.status_code == 200:
        html_content = response.text
        soup = BeautifulSoup(html_content,'html.parser')
        all_quote=soup.find_all('div',class_='quote')           #quote containers
        for q in all_quote:                                     #  loop thru all_quotes one by one
            quote_text = q.find('span',class_='text').text           # from each quote container get text,author
            author_name = q.find('small',class_='author').text
            tag_element = q.find('a',class_='tag')
            tag_text = tag_element.text if tag_element else "no tag"
            quotes_data.append({
                "Quote":quote_text,
                "Author":author_name,
                "Tags":tag_text
            })

        nextBtn = soup.find('li',class_='next')

        if nextBtn is not None:
            link_tag = nextBtn.find('a')
            next_page_url = link_tag['href']
            base_url = "https://quotes.toscrape.com/"+next_page_url
        else:
            print("no more pages found ! scraping finished")
            break
    else:
        print("error")

print(f"Total quotes scraped: {len(quotes_data)}")
print("saving to csv...")

with open('quotes.csv','w',newline="",encoding='utf-8') as f:
    fieldnames = ['Quote','Author','Tags']
    writer = csv.DictWriter(f,fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(quotes_data)
print("data saved")

    