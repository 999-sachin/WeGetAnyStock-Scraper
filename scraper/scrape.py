import requests
from bs4 import BeautifulSoup
import json
import time
import re

BASE_URL = "https://www.wegetanystock.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Cache-Control": "max-age=0",
    "Referer": "https://www.google.com/"
}

def extract_volume_weight(text):
    """Extract volume/weight from product name"""
    patterns = [
        r'(\d+)\s*(ml|ML|mL|millilitres?|milliliters?)',
        r'(\d+)\s*(g|G|grams?|grammes?)',
        r'(\d+)\s*(kg|KG|kilograms?|kilogrammes?)',
        r'(\d+)\s*(l|L|litres?|liters?)',
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(0)
    return ""

def scrape_products():
    products = []
    
    # Create a session to maintain cookies
    session = requests.Session()
    session.headers.update(HEADERS)
    
    # Try different collection URLs
    urls_to_try = [
        "https://www.wegetanystock.com/collections/all",
        "https://www.wegetanystock.com/collections/drinks",
        "https://www.wegetanystock.com/collections/food",
        "https://www.wegetanystock.com/collections/snacks",
    ]
    
    for url in urls_to_try:
        try:
            print(f"Scraping: {url}")
            # First, visit the main page to get cookies
            session.get(BASE_URL, timeout=10)
            time.sleep(2)
            
            response = session.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Try multiple selectors for product items
            selectors = [
                ".product-item",
                ".product-card",
                ".grid-product",
                "[data-product-id]",
                ".product",
                "article.product",
            ]
            
            items = []
            for selector in selectors:
                found_items = soup.select(selector)
                if found_items:
                    items = found_items
                    print(f"Found {len(found_items)} items using selector: {selector}")
                    break
            
            # If no items found, try to find any product-like elements
            if not items:
                # Look for links that might be products
                all_links = soup.find_all("a", href=re.compile(r"/products/"))
                items = all_links[:100]
                print(f"Found {len(items)} product links")
            
            for item in items:
                if len(products) >= 100:
                    break
                
                # Try to extract product name
                name = None
                name_selectors = [
                    ".product-item__title",
                    ".product-title",
                    ".product-name",
                    "h2", "h3", "h4",
                    "[class*='title']",
                    "[class*='name']"
                ]
                
                for selector in name_selectors:
                    name_elem = item.select_one(selector)
                    if name_elem:
                        name = name_elem.get_text(strip=True)
                        break
                
                if not name:
                    # Try getting text from the element itself
                    name = item.get_text(strip=True)
                    if len(name) > 200:  # Too long, probably not a product name
                        continue
                
                if not name or len(name) < 3:
                    continue
                
                # Try to extract price
                price = ""
                price_selectors = [
                    ".price",
                    ".product-price",
                    "[class*='price']",
                    "[data-price]"
                ]
                
                for selector in price_selectors:
                    price_elem = item.select_one(selector)
                    if price_elem:
                        price = price_elem.get_text(strip=True)
                        break
                
                # Try to extract image
                image = ""
                img_elem = item.select_one("img")
                if img_elem:
                    image = img_elem.get("src") or img_elem.get("data-src") or ""
                    if image and not image.startswith("http"):
                        image = BASE_URL + image if image.startswith("/") else BASE_URL + "/" + image
                
                # Extract volume/weight
                volume_weight = extract_volume_weight(name)
                
                product = {
                    "name": name,
                    "price": price,
                    "volume_weight": volume_weight,
                    "image": image
                }
                
                # Avoid duplicates
                if not any(p["name"] == name for p in products):
                    products.append(product)
            
            if len(products) >= 50:
                break
                
            time.sleep(1)  # Be respectful with requests
            
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            continue
    
    # If we still don't have enough products, try the main page
    if len(products) < 50:
        try:
            print("Scraping main page...")
            response = session.get("https://www.wegetanystock.com/", timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")
            
            # Look for any product-like content
            all_text_elements = soup.find_all(string=re.compile(r'[A-Z][a-z]+.*\d+(ml|g|kg|l)', re.IGNORECASE))
            for text in all_text_elements[:50]:
                if len(products) >= 100:
                    break
                name = text.strip()
                if len(name) > 5 and len(name) < 200:
                    volume_weight = extract_volume_weight(name)
                    if not any(p["name"] == name for p in products):
                        products.append({
                            "name": name,
                            "price": "",
                            "volume_weight": volume_weight,
                            "image": ""
                        })
        except Exception as e:
            print(f"Error scraping main page: {e}")
    
    return products

if __name__ == "__main__":
    print("Starting scraper...")
    products = scrape_products()
    
    print(f"Scraped {len(products)} products")
    
    with open("raw_products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print("Raw products saved to raw_products.json")
