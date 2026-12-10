
####Task 1 - visited the robots.txt pages
##https://books.toscrape.com/robots.txt produces a 404 NotFound because it's a website specifically designed for scraping. However, other websites like Wikipedia or Cloudflare, or Durham library have robots.txt pages that allow or disallow crawlers to perform scraping in certain parts of the website. Checking robots.txt before scraping is an important part of ethical scraping.


##Task 2 - search for elements

##Task 3

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
import csv 

options=Options()

options = webdriver.ChromeOptions()
# options.add_argument('--headless')
options.add_experimental_option('detach', True)

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)

driver.get('https://books.toscrape.com/')
print(driver.title)

books = driver.find_elements(By.CSS_SELECTOR,'article.product_pod')
print(len(books))

results=[]

for book in books:
    title=book.find_element(
        By.CSS_SELECTOR, "h3 a"
        ).get_attribute("title")

    price=book.find_element(
        By.CSS_SELECTOR, "p.price_color"
        ).text
    
    rating=book.find_element(
        By.CSS_SELECTOR, "p.star-rating"
    ).get_attribute("class")
    rating=rating.split()[1]
    dict_all={"Title": title, 
              "Price": price, 
              "Rating": rating
               }
    
    results.append(dict_all)
    
df=pd.DataFrame(results)
print (df)


driver.quit()

##Task 4


df.to_csv("get_books.csv", index=False)
with open ("get_books.json", "w", encoding="utf-8") as file: 
    json.dump(results, file, indent=4)




