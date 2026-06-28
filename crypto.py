from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pandas as pd
from datetime import datetime

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://coinmarketcap.com")

coins = []
prices = []

names = driver.find_elements(By.XPATH, "//p[contains(@class,'coin-item-symbol')]")[:10]

for coin in names:
    
    coins.append(coin.text)

timestamp = datetime.now()

data = pd.DataFrame({
    "Coin Name": coins,
    "Timestamp": [timestamp]*len(coins)
})

data.to_csv("crypto_data.csv", index=False)

driver.quit()
input("press enter to exit...")