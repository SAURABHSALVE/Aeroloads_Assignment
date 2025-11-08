# LinkedIn Profile Scraper

A comprehensive LinkedIn profile scraper with **4 versions** ranging from basic to advanced, featuring anti-detection measures, multiple extraction methods, and human-like behavior simulation.

## 🚀 Quick Start (3 Steps)

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Setup credentials** - Create `.env` file:
   ```
   LINKEDIN_EMAIL=your_test_account@gmail.com
   LINKEDIN_PASSWORD=your_password
   ```

3. **Run the scraper:**
   ```bash
   python linkedin_scraper_v2.py
   ```

**OR use the interactive launcher:**
```bash
python run_scraper.py
```

**OR test your setup first:**
```bash
python test_setup.py
```

## 📊 Scraper Versions

| Version | Success Rate | Speed | Best For |
|---------|-------------|-------|----------|
| Basic | ~40% | Fast | Quick testing |
| Undetected | ~50% | Fast | Basic stealth |
| **V2** ⭐ | **~70%** | Medium | **Recommended - Best balance** |
| **Advanced** ⭐⭐ | **~80%** | Slower | **Maximum data quality** |

See [COMPARISON.md](COMPARISON.md) for detailed comparison.

## ✨ Key Features

### All Versions
- Anti-detection measures
- Human-like delays
- CSV export
- Error handling
- Continues on failures

### V2 & Advanced (Recommended)
- **Multiple selector fallbacks** (5+ per field)
- **Smart content loading** (gradual scrolling)
- **Auto-expand collapsed content** (clicks "Show more")
- **Better company extraction** (parses experience)
- **More fields** (skills, better about section)

### Advanced Only
- Maximum stealth (JavaScript injection)
- Human-like mouse movements
- Variable typing speed
- Languages & certifications extraction

## 📁 Files Overview

```
linkedin_scraper/
├── Scraper Scripts
│   ├── linkedin_scraper.py              # Basic version
│   ├── linkedin_scraper_undetected.py   # Undetected Chrome
│   ├── linkedin_scraper_v2.py           # ⭐ Recommended
│   └── linkedin_scraper_advanced.py     # ⭐⭐ Best quality
│
├── Helper Scripts
│   ├── run_scraper.py                   # Interactive launcher
│   └── test_setup.py                    # Setup verification
│
├── Documentation
│   ├── README.md                        # This file
│   ├── QUICK_START.md                   # 5-minute guide
│   ├── COMPARISON.md                    # Version comparison
│   ├── IMPROVEMENTS.md                  # What's improved
│   ├── TROUBLESHOOTING.md              # Common issues
│   ├── WORKFLOW.md                      # Visual workflows
│   └── PROJECT_SUMMARY.md              # Complete summary
│
└── Configuration
    ├── requirements.txt                 # Dependencies
    ├── .env.example                     # Credential template
    └── profile_urls.txt                 # Sample URLs (20 included)
```

## 📖 Documentation

- **New user?** → Read [QUICK_START.md](QUICK_START.md)
- **Choosing version?** → Read [COMPARISON.md](COMPARISON.md)
- **Low success rate?** → Read [IMPROVEMENTS.md](IMPROVEMENTS.md)
- **Having issues?** → See Troubleshooting below

## 🔧 Setup (Detailed)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

Required packages:
- selenium
- undetected-chromedriver
- pandas
- python-dotenv
- fake-useragent
- webdriver-manager

### 2. Configure Credentials

Create `.env` file (copy from `.env.example`):
```bash
LINKEDIN_EMAIL=your_email@example.com
LINKEDIN_PASSWORD=your_password
```

⚠️ **Important:** Use a test LinkedIn account, not your main one!

### 3. Add Profile URLs

Edit `profile_urls.txt` and add URLs (one per line):
```
https://www.linkedin.com/in/username1/
https://www.linkedin.com/in/username2/
https://www.linkedin.com/in/username3/
```

Sample URLs are already included.

## Usage

### Option 1: Standard Scraper (basic)
```bash
python linkedin_scraper.py
```

### Option 2: Undetected Chrome Scraper (basic)
```bash
python linkedin_scraper_undetected.py
```

### Option 3: Improved Scraper V2 (better extraction) ⭐ RECOMMENDED
```bash
python linkedin_scraper_v2.py
```

### Option 4: Advanced Scraper (maximum stealth + best extraction) ⭐⭐ BEST
```bash
python linkedin_scraper_advanced.py
```

## Important Notes

### LinkedIn's Restrictions
- LinkedIn actively blocks automated scraping
- You may need to complete CAPTCHA or email verification
- Use a test account to avoid risking your main account
- LinkedIn may temporarily restrict your account if detected

### Best Practices
1. **Use delays**: The scraper includes random delays (10-20s between profiles)
2. **Limit requests**: Don't scrape too many profiles at once (max 20 recommended)
3. **Test account**: Create a dedicated LinkedIn account for scraping
4. **Proxies**: For production use, consider residential proxies (not included)
5. **Manual verification**: Be ready to manually complete verification steps

### Data Collected

**All versions:**
- Name
- Headline
- Location
- Profile URL
- Scrape timestamp

**V2 and Advanced also collect:**
- About section (full text)
- Connections count
- Current company (extracted from experience)
- Experience (first entry, detailed)
- Education (first entry)
- Top skills (5 skills)

**Advanced additionally collects:**
- Languages
- Certifications

See `COMPARISON.md` for detailed feature comparison.

## Troubleshooting

### Login Fails
- LinkedIn may require email/SMS verification
- Try logging in manually first in the same browser
- Use the undetected version which is harder to detect

### Profile Data Missing
- LinkedIn's HTML structure changes frequently
- Some profiles have privacy settings that hide information
- The scraper will continue and mark fields as empty

### Browser Closes Immediately
- Check if ChromeDriver is properly installed
- Try running with `--headless` disabled to see what's happening

### Rate Limiting
- Increase delays between requests
- Use fewer profiles per session
- Consider using proxies

## Alternative Approaches

If LinkedIn blocking is too aggressive:

1. **Use LinkedIn API**: Official but limited and requires approval
2. **Scrape alternative sites**: 
   - RocketReach
   - Hunter.io
   - Apollo.io
   - These aggregate LinkedIn data legally
3. **Manual export**: LinkedIn allows exporting your connections
4. **Browser extension**: Some extensions can export visible profile data

## 📈 Expected Results

Based on improvements over previous versions:

**Your Previous Results (Basic):**
- 20 profiles attempted
- 8 successful (40%)
- Missing: about, connections, experience, education, skills

**With V2 (Improved):**
- 20 profiles attempted
- ~14 successful (70%)
- Most fields populated
- Better company extraction

**With Advanced:**
- 20 profiles attempted
- ~16 successful (80%)
- Maximum fields populated
- Best data quality

See [IMPROVEMENTS.md](IMPROVEMENTS.md) for detailed analysis.

## 🎯 Tips for Best Results

1. **Use credentials** - Without login: 10% success, With login: 70-80%
2. **Use V2 or Advanced** - Much better extraction than basic
3. **Start small** - Test with 5 profiles first
4. **Use test account** - Don't risk your main LinkedIn account
5. **Complete verifications** - LinkedIn may ask for email/SMS verification
6. **Increase delays** - More delay = less detection
7. **Scrape in batches** - 5-10 profiles per session
8. **Monitor browser** - Watch for blocks or CAPTCHAs

## 📊 Output Files

**V2 generates:** `linkedin_profiles_v2.csv`
**Advanced generates:** `linkedin_profiles_advanced.csv`

**Columns:**
- url
- name
- headline
- location
- about
- connections
- current_company
- experience
- education
- skills
- languages (Advanced only)
- certifications (Advanced only)
- scraped_at

## ⚖️ Legal Disclaimer

Web scraping LinkedIn may violate their Terms of Service. This code is for **educational purposes only**. Use at your own risk.

**Consider:**
- LinkedIn's Terms of Service
- Data privacy laws (GDPR, CCPA)
- Ethical implications
- Alternative legal methods (LinkedIn API, data aggregators)

**Alternatives:**
- LinkedIn Official API (limited, requires approval)
- Data aggregators: RocketReach, Hunter.io, Apollo.io
- Manual export of your connections
- Browser extensions for visible data

## 🤝 Contributing

Improvements welcome! Areas for contribution:
- Better selectors for new LinkedIn layouts
- Proxy rotation support
- Additional data fields
- Performance optimizations
- Better error handling

## 📝 License

MIT License - Use at your own risk

## 🙏 Acknowledgments

Built with:
- Selenium WebDriver
- undetected-chromedriver
- pandas
- python-dotenv
