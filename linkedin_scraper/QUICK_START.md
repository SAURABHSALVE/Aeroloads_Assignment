# Quick Start Guide

## 5-Minute Setup

### Step 1: Install Dependencies (2 min)
```bash
cd linkedin_scraper
pip install -r requirements.txt
```

### Step 2: Setup Credentials (1 min)
Create a `.env` file:
```bash
LINKEDIN_EMAIL=your_test_account@gmail.com
LINKEDIN_PASSWORD=your_password
```

### Step 3: Run the Scraper (2 min)
```bash
python linkedin_scraper_v2.py
```

### Step 4: Check Results
Open `linkedin_profiles_v2.csv`

## What to Expect

Browser opens → Login → Verification (if needed) → Scraping → CSV saved

Takes ~10-15 minutes for 20 profiles

## Common Issues

**"Login failed"** → Check .env credentials
**"Not found"** → Profile is private or not logged in
**Browser closes** → Run: `pip install --upgrade undetected-chromedriver`

## Tips

1. Use a test LinkedIn account
2. Start with 5 profiles to test
3. Complete any verification LinkedIn asks for
4. Don't scrape too fast
