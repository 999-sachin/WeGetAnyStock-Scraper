import json
import re
from brands import detect_brand

def clean_units(text):
    """Standardize units like 'Grams', 'G', 'ml' to standard format (500g, 330ml)"""
    # Convert grams variations to 'g'
    text = re.sub(r"(\d+)\s*(grams?|grammes?)\b", r"\1g", text, flags=re.IGNORECASE)
    text = re.sub(r"(\d+)\s*([Gg])\b(?!\w)", r"\1g", text)  # Standalone 'g' or 'G'
    
    # Convert ml variations to 'ml'
    text = re.sub(r"(\d+)\s*(millilitres?|milliliters?)\b", r"\1ml", text, flags=re.IGNORECASE)
    text = re.sub(r"(\d+)\s*([Mm][Ll])\b(?!\w)", r"\1ml", text)  # Standalone 'ml' or 'ML'
    
    # Convert kg variations
    text = re.sub(r"(\d+)\s*(kilograms?|kilogrammes?)\b", r"\1kg", text, flags=re.IGNORECASE)
    text = re.sub(r"(\d+)\s*([Kk][Gg])\b(?!\w)", r"\1kg", text)
    
    # Convert litres variations
    text = re.sub(r"(\d+)\s*(litres?|liters?)\b", r"\1l", text, flags=re.IGNORECASE)
    text = re.sub(r"(\d+)\s*([Ll])\b(?!\w)", r"\1l", text)
    
    return text

def clean_price_from_name(text):
    """Remove price phrases like 'PMP £1.25', 'PM £1', '£2.00' from product name"""
    # Remove PMP/PM price patterns
    text = re.sub(r"\b(PMP|PM)\s*£?\d+(\.\d{2})?\b", "", text, flags=re.IGNORECASE)
    # Remove standalone price patterns at the end
    text = re.sub(r"\b£\d+(\.\d{2})?\b", "", text)
    # Remove price patterns with 'for' or 'per'
    text = re.sub(r"\b(for|per)\s*£?\d+(\.\d{2})?\b", "", text, flags=re.IGNORECASE)
    return text.strip()

def standardize_casing(text):
    """Standardize product casing (e.g., 'coca cola' → 'Coca Cola')"""
    # First, detect brand and preserve its casing
    brand = detect_brand(text)
    
    # Convert to title case
    text = text.title()
    
    # If brand was detected, restore brand's original casing
    if brand:
        text = re.sub(re.escape(brand), brand, text, flags=re.IGNORECASE)
    
    # Handle special cases
    text = re.sub(r"\bMl\b", "ml", text)
    text = re.sub(r"\bG\b(?!\w)", "g", text)
    text = re.sub(r"\bKg\b", "kg", text)
    text = re.sub(r"\bL\b(?!\w)", "l", text)
    
    return text

def remove_descriptors(text):
    """Remove or transform unnecessary descriptors like 'can', 'bottle', 'bar', 'pack'"""
    # Remove common descriptors (but keep if they're part of a brand name)
    descriptors = [
        r"\b(can|bottle|bar|pack|packs?|pk|pkt|packet|sachet|sachets?)\b",
        r"\b(individual|single|each|piece|pieces?)\b",
    ]
    
    for pattern in descriptors:
        text = re.sub(pattern, "", text, flags=re.IGNORECASE)
    
    # Clean up multiple spaces
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def detect_multipack(text):
    """Detect multipack indicators like '6x250ml', '4pk', '12 pack'"""
    multipack_patterns = [
        r"(\d+)\s*[xX×]\s*(\d+\s*(?:ml|g|kg|l|litres?|liters?|grams?))",  # 6x250ml, 4x500g
        r"(\d+)\s*(?:pack|pk|packs?)\b",  # 4pk, 12 pack
        r"(\d+)\s*[xX×]\s*(\d+)",  # 6x250 (without unit)
    ]
    
    for pattern in multipack_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(0)
    
    return None

def slugify(text):
    """Generate SEO-friendly slug (e.g., 'Coca Cola Zero 330ml' → 'coca-cola-zero-330ml')"""
    # Convert to lowercase
    text = text.lower()
    # Replace spaces and special characters with hyphens
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[_\s]+", "-", text)
    # Remove multiple consecutive hyphens
    text = re.sub(r"-+", "-", text)
    # Remove leading/trailing hyphens
    text = text.strip("-")
    return text

def clean_price(price_text):
    """Extract and clean price from price string"""
    if not price_text:
        return ""
    
    # Extract price value
    price_match = re.search(r"£?\s*(\d+\.?\d*)", price_text)
    if price_match:
        price_value = price_match.group(1)
        # Format as £X.XX
        try:
            price_float = float(price_value)
            return f"£{price_float:.2f}"
        except ValueError:
            return price_text.strip()
    
    return price_text.strip()

def process_product(product):
    """Process a single product through all cleaning steps"""
    original_name = product.get("name", "")
    original_price = product.get("price", "")
    volume_weight = product.get("volume_weight", "")
    image = product.get("image", "")
    
    # Start cleaning
    cleaned = original_name
    
    # Step 1: Remove price from name
    cleaned = clean_price_from_name(cleaned)
    
    # Step 2: Clean units
    cleaned = clean_units(cleaned)
    
    # Step 3: Remove descriptors
    cleaned = remove_descriptors(cleaned)
    
    # Step 4: Standardize casing
    cleaned = standardize_casing(cleaned)
    
    # Step 5: Detect brand
    brand = detect_brand(cleaned)
    
    # Step 6: Detect multipack
    multipack = detect_multipack(original_name)
    
    # Step 7: Generate slug
    slug = slugify(cleaned)
    
    # Step 8: Clean price
    cleaned_price = clean_price(original_price)
    
    return {
        "original_name": original_name,
        "cleaned_name": cleaned,
        "brand": brand if brand else "Unknown",
        "multipack": multipack,
        "slug": slug,
        "price": cleaned_price,
        "volume_weight": volume_weight,
        "image": image
    }

if __name__ == "__main__":
    try:
        with open("raw_products.json", "r", encoding="utf-8") as f:
            products = json.load(f)
    except FileNotFoundError:
        print("Error: raw_products.json not found. Please run scrape.py first.")
        exit(1)
    except json.JSONDecodeError:
        print("Error: raw_products.json is not valid JSON.")
        exit(1)
    
    cleaned_products = []
    
    for product in products:
        cleaned_product = process_product(product)
        cleaned_products.append(cleaned_product)
    
    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(cleaned_products, f, indent=2, ensure_ascii=False)
    
    print(f"Cleaned {len(cleaned_products)} products")
    print("Cleaned data saved to output.json")
