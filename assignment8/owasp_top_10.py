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

driver.get('https://owasp.org/www-project-top-ten/')
links=driver.find_elements("xpath", "//a[@href]")
for link in links:
    if "10 2025" in link.get_attribute("innerHTML"):
        link.click()
        break

if len(driver.window_handles) > 1:
    driver.switch_to.window(driver.window_handles[-1])
print("Current URL:", driver.current_url)

threats = driver.find_elements(
    By.XPATH,
    "//ol//a[contains(., ':2025')]"
)
print (len(threats))
result=[]
for threat in threats:
    print()
    print ()
    dict_all={"Title": threat.text, 
              "Price": threat.get_attribute("href")
               }
    result.append(dict_all)

df = pd.DataFrame(result)
df.to_csv("owasp_top_10.csv", index=False, header=False)

