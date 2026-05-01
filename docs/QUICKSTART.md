# SaaSCUAD Quick Start Guide

This guide will get you up and running with the SaaSCUAD tools in 15 minutes.

## Step 1: Collect Sample Contracts (5 minutes)

### Option A: Use the scraper to get public contracts

```bash
# Run the contract scraper
python contract_scraper.py

# This will:
# - Search USASpending.gov for Salesforce contracts
# - Save results to ./scraped_contracts/
# - Generate a sample FOIA request template
```

**Output:**
- `salesforce_contracts_YYYYMMDD_HHMMSS.json` - Raw contract data
- `salesforce_contracts_YYYYMMDD_HHMMSS.csv` - Spreadsheet format
- `sample_foia_request.txt` - Template for requesting actual contract PDFs

**Important:** The USASpending API gives you contract metadata (amount, dates, agency), but NOT the actual contract PDFs. You'll need to:
1. Use the FOIA template to request PDFs from agencies, OR
2. Upload your own SaaS contracts to annotate

### Option B: Use your own contracts

If you have SaaS contracts you can share:

1. **Anonymize them first:**
   - Remove company name
   - Remove employee names
   - Remove addresses, phone numbers, emails
   - Remove any personally identifying information

2. **Save as PDF or text** in a `contracts/` folder

## Step 2: Run the Annotation Tool (5 minutes)

The annotation tool is a React application. Here's how to run it:

### Quick test with the built artifact

```bash
# The tool is already built as a .jsx file
# You can open it directly in the browser using any of these methods:

# Method 1: Use a local dev server (recommended)
npx serve -s .
# Then open http://localhost:3000/saascuad-annotation-tool.jsx

# Method 2: Use Python's built-in server
python -m http.server 8000
# Then open http://localhost:8000/saascuad-annotation-tool.jsx

# Method 3: Create a simple HTML wrapper
# (see below)
```

### Create an HTML wrapper (easiest for testing)

Create `index.html` in the same directory:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SaaSCUAD Annotation Tool</title>
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
  <div id="root"></div>
  
  <script type="text/babel" src="./saascuad-annotation-tool.jsx"></script>
  <script type="text/babel">
    const root = ReactDOM.createRoot(document.getElementById('root'));
    root.render(<SaaSCUADAnnotationTool />);
  </script>
</body>
</html>
```

Then open `index.html` in your browser!

## Step 3: Annotate Your First Contract (5 minutes)

### Using the sample contract

1. **Click "Load Sample Contract"**
   - This loads a pre-filled Salesforce contract
   - All metadata is already populated

2. **Select a pricing category**
   - Click "Base License Fee" in the left sidebar
   - The category button will highlight

3. **Highlight pricing text**
   - In the contract text, select: `"Sales Cloud Enterprise Edition for 750 named users at $165 per user per month"`
   - A modal will appear

4. **Save the annotation**
   - Click "Save Annotation"
   - The text will be highlighted in the contract
   - The annotation appears in the right sidebar

5. **Repeat for other categories**
   - Select "Volume Discount"
   - Highlight: `"Customer qualifies for a 5% volume discount based on subscription of 500+ users"`
   - Save

6. **Export your work**
   - Click "Export" in the annotations panel
   - Downloads `saascuad_Salesforce_[timestamp].json`

### Understanding the export format

The exported JSON contains:

```json
{
  "metadata": {
    "vendor": "Salesforce",
    "contractType": "Sales Cloud Enterprise",
    "companySize": "750 employees",
    "industry": "Financial Services",
    "contractDate": "2024-03-15",
    "totalValue": "$3,186,000"
  },
  "contract_text": "...",
  "annotations": [
    {
      "id": 1234567890,
      "text": "Sales Cloud Enterprise Edition for 750 named users at $165 per user per month",
      "categoryId": "base_license_fee",
      "extractedValues": {},
      "timestamp": "2026-05-01T12:00:00.000Z"
    }
  ]
}
```

## Next Steps

### For annotators:

1. **Read the full annotation guide**: `saascuad_annotation_schema.yaml`
2. **Practice on 5 sample contracts** to get comfortable
3. **Join the annotator program** (when launched)
4. **Get paid** for high-quality annotations

### For developers:

1. **Clone the full repo structure** (see README.md)
2. **Set up the database** (PostgreSQL)
3. **Build the API** (FastAPI backend)
4. **Train ML models** on annotated data

### For researchers:

1. **Review the methodology** in `docs/methodology.md`
2. **Download the dataset** (when published)
3. **Run baseline experiments**
4. **Publish findings** (with attribution)

## Common Issues

### "The annotation tool won't load"

Make sure you:
- Have an HTML wrapper file (see Step 2)
- Are serving the files via HTTP (not opening the JSX directly)
- Have internet connection (for React CDN)

### "I can't find real contract PDFs"

That's expected! USASpending gives metadata, not PDFs. You need to:
- Submit FOIA requests using the generated template
- Wait 2-4 weeks for responses
- OR use your own contracts (anonymized)

### "How do I know what to annotate?"

Read the annotation schema: `saascuad_annotation_schema.yaml`

Key guidelines:
- Only annotate explicit pricing information
- Include the full sentence/clause
- Be consistent with category selection
- When in doubt, mark as uncertain and note in comments

## Getting Help

- **GitHub Issues**: Report bugs or ask questions
- **Discord**: Join the community (link in README)
- **Email**: hello@saascuad.org

## What You've Built

After completing this guide, you have:

✅ Scraped public contract data from government databases  
✅ Set up the annotation tool  
✅ Annotated your first SaaS contract  
✅ Exported structured pricing data  

**You're now ready to contribute to the SaaSCUAD dataset!**

---

**Next:** Read the full README.md for project overview and roadmap
