# Troubleshooting Guide

## Common Issues and Solutions

### 1. "Login failed" or "Login status unclear"

**Symptoms:**
- Browser opens but doesn't log in
- Redirected to login page repeatedly
- "Login failed" message

**Solutions:**
```
✓ Check .env file exists and has correct format:
  LINKEDIN_EMAIL=your_email@example.com
  LINKEDIN_PASSWORD=your_password

✓ No spaces around = sign
✓ No quotes around values
✓ File is named exactly ".env" (not .env.txt)

✓ Try logging in manually first:
  1. Open Chrome
  2. Go to linkedin.com
  3. Log in with same credentials
  4. If it works manually, try scraper again

✓ Complete any verification LinkedIn asks for:
  - Email verification
  - SMS verification
  - CAPTCHA
  - Security questions
```

### 2. Most fields show "Not found"

**Symptoms:**
- Name, headline found
- But about, experience, education all empty
- Success rate < 30%

**Solutions:**
```
✓ Make sure you're logged in:
  Look for "✓ Login successful!" in output

✓ Try V2 or Advanced version:
  python linkedin_scraper_v2.py
  (Better selectors and extraction)

✓ Check if profiles are public:
  Open URLs manually in browser
  If you can't see data manually, scraper can't either

✓ Increase delays:
  Edit script, change:
  delay = random.uniform(12, 22)
  to:
  delay = random.uniform(20, 30)
```

### 3. Browser closes immediately

**Symptoms:**
- Browser window opens and closes instantly
- No scraping happens
- Error about ChromeDriver

**Solutions:**
```
✓ Update undetected-chromedriver:
  pip install --upgrade undetected-chromedriver

✓ Make sure Chrome is installed:
  Download from: https://www.google.com/chrome/

✓ Try basic version first:
  python linkedin_scraper.py

✓ Check Python version:
  python --version
  (Should be 3.7 or higher)
```

### 4. "Redirected to authwall" or "login"

**Symptoms:**
- Every profile redirects to login page
- Can't access any profiles
- "authwall" in URL

**Solutions:**
```
✓ You're not logged in properly:
  1. Check credentials in .env
  2. Complete any verification LinkedIn asks
  3. Try different LinkedIn account

✓ LinkedIn detected automation:
  1. Use Advanced version (better stealth)
  2. Increase delays to 30-60 seconds
  3. Scrape fewer profiles (5-10 per session)
  4. Wait a few hours before trying again

✓ Your IP may be blocked:
  1. Try from different network
  2. Wait 24 hours
  3. Consider using proxies (not included)
```

### 5. "ModuleNotFoundError" or "ImportError"

**Symptoms:**
- Error: "No module named 'selenium'"
- Error: "No module named 'pandas'"
- Script won't start

**Solutions:**
```
✓ Install dependencies:
  pip install -r requirements.txt

✓ If that fails, install individually:
  pip install selenium
  pip install pandas
  pip install undetected-chromedriver
  pip install python-dotenv
  pip install fake-useragent
  pip install webdriver-manager

✓ Check you're in correct directory:
  cd linkedin_scraper
  ls  (should see requirements.txt)

✓ Try with pip3 instead:
  pip3 install -r requirements.txt
```

### 6. Very slow scraping

**Symptoms:**
- Takes 30+ minutes for 20 profiles
- Browser seems frozen
- Long waits between actions

**Solutions:**
```
✓ This is normal for Advanced version:
  - Uses longer delays for stealth
  - Simulates human behavior
  - More thorough extraction

✓ For faster scraping:
  - Use V2 instead of Advanced
  - Reduce delays (but increases detection risk)
  - Scrape fewer profiles

✓ Don't reduce delays too much:
  - LinkedIn will detect and block you
  - Better to be slow and successful
```

### 7. Some profiles work, others don't

**Symptoms:**
- 50% success rate
- Some profiles complete, others fail
- Inconsistent results

**Solutions:**
```
✓ This is normal:
  - Some profiles are private
  - Some require connections
  - Some are in different regions

✓ To improve:
  - Use V2 or Advanced (better fallbacks)
  - Make sure you're logged in
  - Try profiles of people in your network

✓ Check which profiles fail:
  - Open them manually in browser
  - If you can't see data, scraper can't either
```

### 8. "CAPTCHA" or "Unusual activity detected"

**Symptoms:**
- LinkedIn asks to verify you're human
- CAPTCHA appears
- "Unusual activity" message

**Solutions:**
```
✓ Complete the CAPTCHA manually:
  - Don't close the browser
  - Complete the verification
  - Press Enter in terminal to continue

✓ Prevent future CAPTCHAs:
  - Use Advanced version (better stealth)
  - Increase delays (30+ seconds)
  - Scrape fewer profiles per session
  - Use test account that looks real:
    * Complete profile
    * Add connections
    * Join groups
    * Post occasionally

✓ If CAPTCHAs persist:
  - Wait 24 hours
  - Try different account
  - Consider proxies
```

### 9. CSV file is empty or has errors

**Symptoms:**
- CSV file created but empty
- CSV has only headers
- CSV has encoding issues

**Solutions:**
```
✓ Check if scraping completed:
  - Look for "✓ Saved to..." message
  - Check terminal output for errors

✓ Try opening with different program:
  - Excel may have encoding issues
  - Try: Google Sheets, LibreOffice, or text editor

✓ Check the file:
  - Make sure it's not 0 bytes
  - Look for linkedin_profiles_v2.csv or linkedin_profiles_advanced.csv

✓ If still empty:
  - Scraping may have failed completely
  - Check other error messages
  - Try with just 1-2 profiles first
```

### 10. "Permission denied" or "Access denied"

**Symptoms:**
- Can't create .env file
- Can't write CSV file
- Permission errors

**Solutions:**
```
✓ Run with proper permissions:
  - On Windows: Run as Administrator
  - On Mac/Linux: Check file permissions

✓ Check directory permissions:
  - Make sure you can write to folder
  - Try different folder

✓ Close other programs:
  - Close Excel if CSV is open
  - Close other Python scripts
```

## Still Having Issues?

### Debug Checklist

Run through this checklist:

```
□ Python 3.7+ installed (python --version)
□ All dependencies installed (pip list)
□ .env file exists with correct credentials
□ profile_urls.txt has valid URLs
□ Chrome browser installed
□ Can log into LinkedIn manually
□ Using V2 or Advanced version
□ Watching browser window for errors
□ Completing any verifications LinkedIn asks
□ Not scraping too fast (15+ second delays)
□ Using test account, not main account
```

### Test Your Setup

Run the test script:
```bash
python test_setup.py
```

This will check:
- Dependencies
- Credentials
- Profile URLs
- Chrome driver
- Scraper files

### Get More Information

Enable verbose output by watching the browser:
1. Don't minimize the browser window
2. Watch what happens
3. Note where it fails
4. Check terminal output

### Last Resort

If nothing works:

1. **Try the basic version:**
   ```bash
   python linkedin_scraper.py
   ```

2. **Try with just 1 profile:**
   Edit profile_urls.txt to have only 1 URL

3. **Try a different profile:**
   Use a very public profile (like Bill Gates)

4. **Check LinkedIn status:**
   LinkedIn may be down or blocking your region

5. **Wait and try later:**
   Your IP/account may be temporarily blocked

## Prevention Tips

To avoid issues:

1. **Start small** - Test with 2-3 profiles first
2. **Use test account** - Create dedicated LinkedIn account
3. **Don't rush** - Use default delays
4. **Monitor browser** - Watch for issues
5. **Read output** - Terminal shows what's happening
6. **Check results** - Open CSV after each run
7. **Be patient** - Scraping takes time
8. **Stay legal** - Respect LinkedIn's ToS

## Need More Help?

1. Read the error message carefully
2. Check this guide for that specific error
3. Run test_setup.py to verify configuration
4. Try with fewer profiles
5. Try different scraper version
6. Check if LinkedIn is blocking you
