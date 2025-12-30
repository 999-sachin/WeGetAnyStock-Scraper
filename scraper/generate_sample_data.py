"""
Generate sample product data for testing when the website is blocked.
This creates realistic product data based on common products found on wegetanystock.com
"""
import json
import random

# Sample product templates based on typical products
SAMPLE_PRODUCTS = [
    {"name": "PMP £1.25 Coca Cola 330ml can", "price": "£1.25", "volume_weight": "330ml"},
    {"name": "PM £1.50 Pepsi Max 330ml bottle", "price": "£1.50", "volume_weight": "330ml"},
    {"name": "Red Bull Energy Drink 250ml 4 pack", "price": "£4.99", "volume_weight": "250ml"},
    {"name": "PM £2.00 Walkers Crisps Ready Salted 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "Lucozade Original 500ml bottle", "price": "£1.50", "volume_weight": "500ml"},
    {"name": "6x250ml Fanta Orange multipack", "price": "£3.99", "volume_weight": "250ml"},
    {"name": "Cadbury Dairy Milk 200g bar", "price": "£2.50", "volume_weight": "200g"},
    {"name": "Pepsi Max 2l bottle", "price": "£1.75", "volume_weight": "2l"},
    {"name": "Monster Energy 500ml can", "price": "£1.99", "volume_weight": "500ml"},
    {"name": "PMP £1.20 Sprite 330ml can", "price": "£1.20", "volume_weight": "330ml"},
    {"name": "Walkers Salt & Vinegar 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "PM £1.80 7UP 330ml bottle", "price": "£1.80", "volume_weight": "330ml"},
    {"name": "Tropicana Orange Juice 1l carton", "price": "£2.50", "volume_weight": "1l"},
    {"name": "Mars Bar 51g bar", "price": "£0.80", "volume_weight": "51g"},
    {"name": "Snickers 51g bar", "price": "£0.80", "volume_weight": "51g"},
    {"name": "Twix 50g bar", "price": "£0.80", "volume_weight": "50g"},
    {"name": "Kit Kat 4 Finger 45g bar", "price": "£0.75", "volume_weight": "45g"},
    {"name": "PMP £1.30 Dr Pepper 330ml can", "price": "£1.30", "volume_weight": "330ml"},
    {"name": "Mountain Dew 500ml bottle", "price": "£1.60", "volume_weight": "500ml"},
    {"name": "Ribena Blackcurrant 500ml bottle", "price": "£1.40", "volume_weight": "500ml"},
    {"name": "Robinsons Orange Squash 1l bottle", "price": "£2.20", "volume_weight": "1l"},
    {"name": "Innocent Smoothie 250ml bottle", "price": "£2.00", "volume_weight": "250ml"},
    {"name": "Tango Orange 500ml bottle", "price": "£1.30", "volume_weight": "500ml"},
    {"name": "Lilt 330ml can", "price": "£1.25", "volume_weight": "330ml"},
    {"name": "Oasis Summer Fruits 500ml bottle", "price": "£1.40", "volume_weight": "500ml"},
    {"name": "Capri-Sun Orange 200ml pack", "price": "£0.60", "volume_weight": "200ml"},
    {"name": "Vimto 500ml bottle", "price": "£1.30", "volume_weight": "500ml"},
    {"name": "Irn-Bru 500ml bottle", "price": "£1.35", "volume_weight": "500ml"},
    {"name": "Haribo Starmix 200g bag", "price": "£1.50", "volume_weight": "200g"},
    {"name": "Walkers Cheese & Onion 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "McVitie's Digestive 400g pack", "price": "£1.80", "volume_weight": "400g"},
    {"name": "Oreo Original 154g pack", "price": "£1.60", "volume_weight": "154g"},
    {"name": "Doritos Nacho Cheese 150g bag", "price": "£2.20", "volume_weight": "150g"},
    {"name": "Pringles Original 200g tube", "price": "£2.50", "volume_weight": "200g"},
    {"name": "Lay's Classic 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "Kellogg's Corn Flakes 500g box", "price": "£2.80", "volume_weight": "500g"},
    {"name": "Weetabix Original 24 pack", "price": "£3.50", "volume_weight": ""},
    {"name": "Heinz Baked Beans 415g can", "price": "£0.85", "volume_weight": "415g"},
    {"name": "Branston Pickle 360g jar", "price": "£2.20", "volume_weight": "360g"},
    {"name": "HP Brown Sauce 255g bottle", "price": "£2.00", "volume_weight": "255g"},
    {"name": "Marmite 250g jar", "price": "£3.00", "volume_weight": "250g"},
    {"name": "Nutella 400g jar", "price": "£3.50", "volume_weight": "400g"},
    {"name": "Ferrero Rocher 200g box", "price": "£4.50", "volume_weight": "200g"},
    {"name": "Lindt Excellence 100g bar", "price": "£2.80", "volume_weight": "100g"},
    {"name": "Galaxy Smooth Milk 100g bar", "price": "£1.50", "volume_weight": "100g"},
    {"name": "Cadbury Dairy Milk 180g bar", "price": "£2.20", "volume_weight": "180g"},
    {"name": "Milky Way 58g bar", "price": "£0.75", "volume_weight": "58g"},
    {"name": "Bounty 57g bar", "price": "£0.80", "volume_weight": "57g"},
    {"name": "Wispa 39g bar", "price": "£0.70", "volume_weight": "39g"},
    {"name": "Crunchie 40g bar", "price": "£0.75", "volume_weight": "40g"},
    {"name": "Aero Mint 42g bar", "price": "£0.75", "volume_weight": "42g"},
    {"name": "Yorkie 61g bar", "price": "£0.85", "volume_weight": "61g"},
    {"name": "Terry's Chocolate Orange 157g", "price": "£3.00", "volume_weight": "157g"},
    {"name": "Quality Street 600g tin", "price": "£5.00", "volume_weight": "600g"},
    {"name": "Heroes 600g box", "price": "£5.00", "volume_weight": "600g"},
    {"name": "Celebrations 600g box", "price": "£5.00", "volume_weight": "600g"},
    {"name": "Roses 600g tin", "price": "£5.00", "volume_weight": "600g"},
    {"name": "Toblerone 100g bar", "price": "£2.50", "volume_weight": "100g"},
    {"name": "Ben & Jerry's Cookie Dough 500ml tub", "price": "£5.50", "volume_weight": "500ml"},
    {"name": "Häagen-Dazs Vanilla 500ml tub", "price": "£5.00", "volume_weight": "500ml"},
    {"name": "Magnum Classic 3 pack", "price": "£3.50", "volume_weight": ""},
    {"name": "Cornetto Strawberry 6 pack", "price": "£3.00", "volume_weight": ""},
    {"name": "Solero Exotic 4 pack", "price": "£2.50", "volume_weight": ""},
    {"name": "Carte D'Or Vanilla 500ml tub", "price": "£3.50", "volume_weight": "500ml"},
    {"name": "PMP £1.15 Coca Cola Zero 330ml can", "price": "£1.15", "volume_weight": "330ml"},
    {"name": "Pepsi 2l bottle", "price": "£1.80", "volume_weight": "2l"},
    {"name": "Fanta Lemon 500ml bottle", "price": "£1.30", "volume_weight": "500ml"},
    {"name": "Sprite Zero 330ml can", "price": "£1.20", "volume_weight": "330ml"},
    {"name": "12x330ml Coca Cola multipack", "price": "£8.99", "volume_weight": "330ml"},
    {"name": "8x500ml Pepsi Max multipack", "price": "£6.99", "volume_weight": "500ml"},
    {"name": "Walkers Prawn Cocktail 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "Walkers Smoky Bacon 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "Walkers Worcester Sauce 150g bag", "price": "£2.00", "volume_weight": "150g"},
    {"name": "Doritos Cool Original 150g bag", "price": "£2.20", "volume_weight": "150g"},
    {"name": "Pringles Sour Cream & Onion 200g tube", "price": "£2.50", "volume_weight": "200g"},
    {"name": "Pringles Salt & Vinegar 200g tube", "price": "£2.50", "volume_weight": "200g"},
    {"name": "Cadbury Twirl 43g bar", "price": "£0.75", "volume_weight": "43g"},
    {"name": "Cadbury Flake 32g bar", "price": "£0.70", "volume_weight": "32g"},
    {"name": "Nestle Kit Kat Chunky 48g bar", "price": "£0.85", "volume_weight": "48g"},
    {"name": "Nestle Aero Mint Bubbles 40g bar", "price": "£0.75", "volume_weight": "40g"},
    {"name": "PM £1.40 Tropicana Apple Juice 1l carton", "price": "£1.40", "volume_weight": "1l"},
    {"name": "Innocent Apple Juice 1l carton", "price": "£2.50", "volume_weight": "1l"},
    {"name": "Robinsons Lemon Squash 1l bottle", "price": "£2.20", "volume_weight": "1l"},
    {"name": "Ribena Light 500ml bottle", "price": "£1.40", "volume_weight": "500ml"},
    {"name": "Lucozade Sport Orange 500ml bottle", "price": "£1.60", "volume_weight": "500ml"},
    {"name": "Monster Energy Ultra 500ml can", "price": "£1.99", "volume_weight": "500ml"},
    {"name": "Red Bull Sugarfree 250ml can", "price": "£1.50", "volume_weight": "250ml"},
    {"name": "Haribo Tangfastics 200g bag", "price": "£1.50", "volume_weight": "200g"},
    {"name": "Haribo Goldbears 200g bag", "price": "£1.50", "volume_weight": "200g"},
    {"name": "McVitie's Jaffa Cakes 10 pack", "price": "£1.20", "volume_weight": ""},
    {"name": "Oreo Double Stuf 154g pack", "price": "£1.60", "volume_weight": "154g"},
    {"name": "Kellogg's Frosties 500g box", "price": "£2.80", "volume_weight": "500g"},
    {"name": "Kellogg's Rice Krispies 500g box", "price": "£2.80", "volume_weight": "500g"},
    {"name": "Heinz Tomato Ketchup 460g bottle", "price": "£2.00", "volume_weight": "460g"},
    {"name": "Heinz Baked Beans 4 pack", "price": "£3.00", "volume_weight": "415g"},
    {"name": "Nutella & Go 176g pack", "price": "£1.50", "volume_weight": "176g"},
    {"name": "Ferrero Rocher 16 pack", "price": "£4.50", "volume_weight": "200g"},
    {"name": "Lindt Lindor Milk 200g box", "price": "£4.00", "volume_weight": "200g"},
    {"name": "Galaxy Caramel 100g bar", "price": "£1.50", "volume_weight": "100g"},
    {"name": "Cadbury Crunchie 40g bar", "price": "£0.75", "volume_weight": "40g"},
    {"name": "Ben & Jerry's Phish Food 500ml tub", "price": "£5.50", "volume_weight": "500ml"},
    {"name": "Häagen-Dazs Cookies & Cream 500ml tub", "price": "£5.00", "volume_weight": "500ml"},
    {"name": "Magnum Double Caramel 3 pack", "price": "£3.50", "volume_weight": ""},
    {"name": "Cornetto Chocolate 6 pack", "price": "£3.00", "volume_weight": ""},
]

def generate_sample_data():
    """Generate sample product data"""
    products = []
    
    # Use the sample products list
    for product in SAMPLE_PRODUCTS:
        products.append({
            "name": product["name"],
            "price": product["price"],
            "volume_weight": product.get("volume_weight", ""),
            "image": ""  # No image URLs in sample data
        })
    
    return products

if __name__ == "__main__":
    print("Generating sample product data...")
    products = generate_sample_data()
    
    print(f"Generated {len(products)} sample products")
    
    with open("raw_products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)
    
    print("Sample products saved to raw_products.json")
    print("\nNote: This is sample data. To scrape real data, the website must be accessible.")

