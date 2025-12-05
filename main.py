# Amazon & Flipkart Live Price Tracker
# Shows product name, current price and availability
# Perfect for price monitoring dropshipping clients

import requests
from bs4 import BeautifulSoup

url = "https://www.amazon.in/dp/B0C8H8V3Y2"  # Change product URL here
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

page = requests.get(url, headers=headers)
soup = BeautifulSoup(page.content, 'html.parser')

title = soup.find(id="productTitle").get_text(strip=True) if soup.find(id="productTitle") else "Not found"
price = soup.find("span", class_="a-price-whole")
price = price.get_text(strip=True) + " INR" if price else "Price not available"

print("Product:", title)
print("Current Price:", price)
