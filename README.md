# WeGetAnyStock Scraper & Product Data Cleaner

A complete web scraping and data processing solution for extracting and cleaning product data from wegetanystock.com.

## Features

- **Web Scraping**: Scrapes 50-100+ product listings from wegetanystock.com
- **Data Cleaning**: 
  - Standardizes units (Grams, G, ml → 500g, 330ml)
  - Removes price phrases (PMP £1.25, PM £1, etc.)
  - Standardizes product casing (coca cola → Coca Cola)
  - Removes unnecessary descriptors (can, bottle, bar, pack)
- **Brand Detection**: Detects 70+ popular brands automatically
- **Multipack Detection**: Identifies multipack indicators (6x250ml, 4pk, etc.)
- **SEO Slug Generation**: Creates URL-friendly slugs
- **React UI**: Interactive preview interface for testing product name cleaning

## Project Structure

```
wegetanystock-scraper/
├── scraper/
│   ├── scrape.py          # Main scraper script
│   ├── clean_data.py      # Data cleaning and processing
│   ├── brands.py          # Brand detection logic
│   ├── raw_products.json  # Raw scraped data
│   └── output.json        # Cleaned product data
├── react-ui/
│   └── react-ui/          # React application
│       ├── src/
│       │   ├── App.js      # Main React component
│       │   └── App.css    # Styling
│       └── public/
└── requirements.txt       # Python dependencies
```

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Scraper

```bash
cd scraper
python scrape.py
```

This will:
- Scrape products from wegetanystock.com
- Save raw data to `raw_products.json`

### 3. Clean the Data

```bash
python clean_data.py
```

This will:
- Process all products through cleaning logic
- Detect brands and multipacks
- Generate SEO slugs
- Save cleaned data to `output.json`

### 4. Setup React UI

```bash
cd react-ui/react-ui
npm install
```

### 5. Copy Output JSON to React Public Folder

Copy the cleaned output.json to the React public folder so it can be accessed:

**Windows:**
```bash
copy ..\..\scraper\output.json public\output.json
```

**Linux/Mac:**
```bash
cp ../../scraper/output.json public/output.json
```

### 6. Run React App

```bash
npm start
```

The app will open at `http://localhost:3000`

## Usage

### Scraping Products

The scraper automatically:
- Tries multiple collection pages
- Handles different product layouts
- Extracts: name, price, volume/weight, image URL
- Saves to `raw_products.json`

### Data Cleaning

The cleaning script processes each product:
- **Unit Standardization**: Converts all unit variations to standard format
- **Price Removal**: Strips price information from product names
- **Casing**: Applies proper title case while preserving brand names
- **Descriptor Removal**: Removes common packaging descriptors
- **Brand Detection**: Matches against 70+ known brands
- **Multipack Detection**: Identifies pack quantities
- **Slug Generation**: Creates SEO-friendly URLs

### React UI

The React interface allows you to:
1. **Input Product Names**: Type or paste product names to see cleaning results
2. **Preview Results**: See original name, cleaned name, brand, multipack, and slug
3. **View Scraped Products**: Browse all scraped and cleaned products in a table

## Example Output

**Input:**
```
PMP £1.25 coca cola 330ml can
```

**Output:**
- Original Name: `PMP £1.25 coca cola 330ml can`
- Cleaned Name: `Coca Cola 330ml`
- Brand: `Coca-Cola`
- Multipack: `None`
- Slug: `coca-cola-330ml`

## Brand Detection

The system detects 70+ brands including:
- Soft drinks: Coca-Cola, Pepsi, Red Bull, Lucozade, Fanta, Sprite
- Snacks: Walkers, Pringles, Doritos, Oreo
- Chocolate: Cadbury, Mars, Nestle, Lindt, Galaxy
- And many more...

## Bonus Features

✅ Multipack detection (6x250ml, 4pk, etc.)
✅ SEO slug generation
✅ JSON output format
✅ React UI with live preview
✅ Responsive design

## Troubleshooting

### Scraper returns no products
- The website structure may have changed
- Check your internet connection
- Verify the website is accessible

### React app can't find output.json
- Make sure you've copied `output.json` to `react-ui/react-ui/public/`
- Check that the file exists and is valid JSON

### Brand not detected
- Add the brand to `scraper/brands.py` in the `BRANDS` list

## Notes

- The scraper respects rate limits with delays between requests
- All data is saved in UTF-8 encoding
- The React UI includes client-side cleaning logic for testing

## License

This project is for educational purposes. Please respect the website's terms of service and robots.txt when scraping.

