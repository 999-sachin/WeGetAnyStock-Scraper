# Quick Start Guide

## Prerequisites
- Python 3.7+
- Node.js and npm

## Step-by-Step Setup

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Scraper
```bash
cd scraper
python scrape.py
```

### 3. Clean the Data
```bash
python clean_data.py
```

### 4. Setup React App
```bash
cd ../react-ui/react-ui
npm install
```

### 5. Copy Output to React Public Folder

**Windows:**
```bash
copy ..\..\scraper\output.json public\output.json
```

**Linux/Mac:**
```bash
cp ../../scraper/output.json public/output.json
```

### 6. Start React App
```bash
npm start
```

## Or Use the Automated Script

**Windows:**
```bash
run_scraper.bat
```

**Linux/Mac:**
```bash
chmod +x run_scraper.sh
./run_scraper.sh
```

Then start the React app:
```bash
cd react-ui/react-ui
npm start
```

## What You'll Get

- **raw_products.json**: Raw scraped data from the website
- **output.json**: Cleaned and processed product data with:
  - Standardized units
  - Removed price phrases
  - Proper casing
  - Detected brands
  - Multipack information
  - SEO-friendly slugs

## React UI Features

1. **Input Field**: Type product names to see cleaning results in real-time
2. **Preview Section**: Shows original name, cleaned name, brand, multipack, and slug
3. **Product Table**: Displays all scraped products with full details

## Troubleshooting

- If scraper returns no products, the website structure may have changed
- If React can't find output.json, make sure you copied it to the public folder
- Check browser console for any JavaScript errors

