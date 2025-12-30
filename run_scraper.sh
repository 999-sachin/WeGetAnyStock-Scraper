#!/bin/bash

echo "Starting WeGetAnyStock Scraper..."
echo

cd scraper
echo "Running scraper..."
python3 scrape.py
echo

echo "Cleaning data..."
python3 clean_data.py
echo

echo "Copying output.json to React public folder..."
cp output.json ../react-ui/react-ui/public/output.json
echo

echo "Done! You can now run the React app with: cd react-ui/react-ui && npm start"

