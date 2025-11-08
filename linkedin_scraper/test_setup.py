#!/usr/bin/env python3
"""
Test script to verify your setup is correct
Run this before scraping to catch issues early
"""

import os
import sys

def test_dependencies():
    """Test if all required packages are installed"""
    print("\n" + "="*60)
    print("TESTING DEPENDENCIES")
    print("="*60)
    
    required = {
        'selenium': 'selenium',
        'pandas': 'pandas',
        'undetected_chromedriver': 'undetected-chromedriver',
        'dotenv': 'python-dotenv',
        'fake_useragent': 'fake-useragent',
        'webdriver_manager': 'webdriver-manager'
    }
    
    missing = []
    
    for module, package in required.items():
        try:
            __import__(module)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print(f"\n❌ Missing packages: {', '.join(missing)}")
        print(f"\nInstall with: pip install {' '.join(missing)}")
        return False
    else:
        print("\n✓ All dependencies installed!")
        return True

def test_env_file():
    """Test if .env file exists and has credentials"""
    print("\n" + "="*60)
    print("TESTING CREDENTIALS")
    print("="*60)
    
    if not os.path.exists('.env'):
        print("✗ .env file not found")
        print("\nCreate .env file with:")
        print("LINKEDIN_EMAIL=your_email@example.com")
        print("LINKEDIN_PASSWORD=your_password")
        return False
    
    print("✓ .env file exists")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email:
        print("✗ LINKEDIN_EMAIL not set in .env")
        return False
    
    if not password:
        print("✗ LINKEDIN_PASSWORD not set in .env")
        return False
    
    print(f"✓ Email: {email}")
    print(f"✓ Password: {'*' * len(password)}")
    
    return True

def test_profile_urls():
    """Test if profile_urls.txt exists and has valid URLs"""
    print("\n" + "="*60)
    print("TESTING PROFILE URLS")
    print("="*60)
    
    if not os.path.exists('profile_urls.txt'):
        print("✗ profile_urls.txt not found")
        print("\nCreate profile_urls.txt with LinkedIn profile URLs")
        print("One URL per line, e.g.:")
        print("https://www.linkedin.com/in/username/")
        return False
    
    print("✓ profile_urls.txt exists")
    
    with open('profile_urls.txt', 'r') as f:
        lines = f.readlines()
    
    urls = [line.strip() for line in lines if line.strip() and line.strip().startswith('http')]
    
    if not urls:
        print("✗ No valid URLs found")
        print("\nAdd LinkedIn profile URLs to profile_urls.txt")
        print("Format: https://www.linkedin.com/in/username/")
        return False
    
    print(f"✓ Found {len(urls)} valid URLs")
    
    # Show first 3 URLs
    print("\nFirst 3 URLs:")
    for i, url in enumerate(urls[:3], 1):
        print(f"  {i}. {url}")
    
    if len(urls) > 3:
        print(f"  ... and {len(urls) - 3} more")
    
    return True

def test_chrome():
    """Test if Chrome/Chromium is available"""
    print("\n" + "="*60)
    print("TESTING CHROME")
    print("="*60)
    
    try:
        import undetected_chromedriver as uc
        print("✓ undetected_chromedriver imported")
        
        # Try to create a driver (will download chromedriver if needed)
        print("⏳ Testing Chrome driver (this may take a moment)...")
        
        options = uc.ChromeOptions()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        driver = uc.Chrome(options=options, version_main=None)
        driver.quit()
        
        print("✓ Chrome driver works!")
        return True
        
    except Exception as e:
        print(f"✗ Chrome driver error: {e}")
        print("\nMake sure Chrome or Chromium is installed")
        return False

def test_scraper_files():
    """Test if scraper files exist"""
    print("\n" + "="*60)
    print("TESTING SCRAPER FILES")
    print("="*60)
    
    files = [
        'linkedin_scraper.py',
        'linkedin_scraper_undetected.py',
        'linkedin_scraper_v2.py',
        'linkedin_scraper_advanced.py'
    ]
    
    all_exist = True
    
    for file in files:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_exist = False
    
    return all_exist

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("LINKEDIN SCRAPER SETUP TEST")
    print("="*60)
    print("\nThis will verify your setup is correct before scraping")
    
    results = {
        'Dependencies': test_dependencies(),
        'Credentials': test_env_file(),
        'Profile URLs': test_profile_urls(),
        'Scraper Files': test_scraper_files(),
        'Chrome': test_chrome()
    }
    
    print("\n" + "="*60)
    print("TEST RESULTS")
    print("="*60)
    
    for test, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} - {test}")
    
    all_passed = all(results.values())
    
    if all_passed:
        print("\n" + "="*60)
        print("✓ ALL TESTS PASSED!")
        print("="*60)
        print("\nYou're ready to scrape!")
        print("\nRecommended command:")
        print("  python linkedin_scraper_v2.py")
        print("\nOr use the launcher:")
        print("  python run_scraper.py")
    else:
        print("\n" + "="*60)
        print("✗ SOME TESTS FAILED")
        print("="*60)
        print("\nPlease fix the issues above before scraping")
    
    return all_passed

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠ Test interrupted")
        sys.exit(1)
