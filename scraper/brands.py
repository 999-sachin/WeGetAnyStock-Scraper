BRANDS = [
    "Coca-Cola",
    "Coca Cola",
    "Pepsi",
    "Red Bull",
    "Lucozade",
    "Monster",
    "Nestle",
    "Nestlé",
    "Cadbury",
    "Mars",
    "Snickers",
    "Twix",
    "Kit Kat",
    "KitKat",
    "Fanta",
    "Sprite",
    "7UP",
    "7-Up",
    "Dr Pepper",
    "Dr. Pepper",
    "Mountain Dew",
    "Tropicana",
    "Ribena",
    "Robinsons",
    "Innocent",
    "Tango",
    "Lilt",
    "Oasis",
    "Capri-Sun",
    "Capri Sun",
    "Vimto",
    "Irn-Bru",
    "Irn Bru",
    "Haribo",
    "Walkers",
    "McVitie's",
    "McVities",
    "McVities",
    "McVitie",
    "Digestive",
    "Oreo",
    "Doritos",
    "Pringles",
    "Lay's",
    "Lays",
    "Kellogg's",
    "Kelloggs",
    "Weetabix",
    "Heinz",
    "Branston",
    "HP",
    "Marmite",
    "Nutella",
    "Ferrero Rocher",
    "Lindt",
    "Galaxy",
    "Dairy Milk",
    "Milky Way",
    "Bounty",
    "Wispa",
    "Crunchie",
    "Aero",
    "Yorkie",
    "Terry's Chocolate Orange",
    "Terrys",
    "Quality Street",
    "Heroes",
    "Celebrations",
    "Roses",
    "Toblerone",
    "Ben & Jerry's",
    "Ben and Jerrys",
    "Häagen-Dazs",
    "Haagen Dazs",
    "Magnum",
    "Cornetto",
    "Solero",
    "Carte D'Or",
    "Carte DOr",
]

def detect_brand(name):
    """
    Detect brand name from product name.
    Returns the brand if found, otherwise returns None.
    """
    name_lower = name.lower()
    
    # Sort brands by length (longest first) to match longer brand names first
    sorted_brands = sorted(BRANDS, key=len, reverse=True)
    
    for brand in sorted_brands:
        brand_lower = brand.lower()
        # Check if brand name appears in the product name
        if brand_lower in name_lower:
            # Return the original brand name (with proper capitalization)
            return brand
    
    return None
