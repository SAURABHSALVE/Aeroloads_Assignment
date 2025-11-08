"""
Focused LinkedIn Scraper - 5 Core Fields with Maximum Accuracy
Fields: Name, Headline, Location, Current Company, About
"""

import time
import random
import os
import json
from datetime import datetime
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

class FocusedLinkedInScraper:
    def __init__(self, email=None, password=None):
        self.email = email or os.getenv('LINKEDIN_EMAIL')
        self.password = password or os.getenv('LINKEDIN_PASSWORD')
        self.driver = None
        self.profiles_data = []
        self.json_data = {}
        
    def setup_driver(self):
        """Setup Chrome driver"""
        print("⏳ Setting up Chrome driver...")
        
        options = uc.ChromeOptions()
        options.add_argument('--start-maximized')
        
        try:
            self.driver = uc.Chrome(options=options, version_main=None)
            self.driver.set_page_load_timeout(40)
            print("✓ Chrome driver initialized")
            return True
        except Exception as e:
            print(f"✗ Driver setup failed: {e}")
            return False
    
    def login(self):
        """Login to LinkedIn"""
        try:
            print("\n" + "="*60)
            print("LOGGING IN")
            print("="*60)
            
            self.driver.get("https://www.linkedin.com/login")
            time.sleep(random.uniform(4, 6))
            
            email_field = WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            
            email_field.clear()
            time.sleep(0.5)
            
            for char in self.email:
                email_field.send_keys(char)
                time.sleep(random.uniform(0.08, 0.15))
            
            print(f"✓ Email entered")
            time.sleep(random.uniform(1, 2))
            
            password_field = self.driver.find_element(By.ID, "password")
            password_field.clear()
            time.sleep(0.5)
            
            for char in self.password:
                password_field.send_keys(char)
                time.sleep(random.uniform(0.08, 0.15))
            
            print("✓ Password entered")
            time.sleep(random.uniform(1, 2))
            
            login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            login_button.click()
            
            print("⏳ Logging in...")
            time.sleep(random.uniform(8, 12))
            
            current_url = self.driver.current_url
            
            if "checkpoint" in current_url or "challenge" in current_url:
                print("\n" + "!"*60)
                print("⚠ VERIFICATION REQUIRED")
                print("!"*60)
                print("Complete verification in browser, then press Enter...")
                input()
                time.sleep(3)
                current_url = self.driver.current_url
            
            if any(x in current_url for x in ["feed", "mynetwork", "in/", "messaging"]):
                print("✓ Login successful!")
                return True
            else:
                print("⚠ Login status unclear, continuing...")
                return True
                
        except Exception as e:
            print(f"✗ Login error: {e}")
            return False
    
    def extract_json_ld(self):
        """Extract JSON-LD structured data"""
        try:
            scripts = self.driver.find_elements(By.XPATH, "//script[@type='application/ld+json']")
            
            for script in scripts:
                try:
                    script_text = self.driver.execute_script("return arguments[0].textContent;", script)
                    if script_text:
                        data = json.loads(script_text)
                        
                        if isinstance(data, list):
                            for item in data:
                                if item.get('@type') == 'Person':
                                    self.json_data = item
                                    return self.json_data
                        elif isinstance(data, dict) and data.get('@type') == 'Person':
                            self.json_data = data
                            return self.json_data
                except:
                    continue
        except:
            pass
        
        return {}
    
    def extract_name(self):
        """Extract name - HIGHEST PRIORITY"""
        # Method 1: JSON-LD (most reliable)
        if self.json_data:
            name = self.json_data.get('name', '')
            if name and len(name) > 2:
                return name.strip()
        
        # Method 2: Primary h1 selector
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "h1.text-heading-xlarge"))
            )
            text = element.text.strip()
            if text and len(text) > 2:
                return text
        except:
            pass
        
        # Method 3: Alternative h1 selectors
        selectors = [
            "h1.top-card-layout__title",
            "section.top-card-layout h1",
            "div.ph5 h1",
            "h1.inline.t-24"
        ]
        
        for selector in selectors:
            try:
                element = self.driver.find_element(By.CSS_SELECTOR, selector)
                text = element.text.strip()
                if text and len(text) > 2 and len(text) < 100:
                    return text
            except:
                continue
        
        # Method 4: XPath fallback
        try:
            element = self.driver.find_element(By.XPATH, "//h1[contains(@class, 'text-heading')]")
            text = element.text.strip()
            if text and len(text) > 2:
                return text
        except:
            pass
        
        return ""
    
    def extract_headline(self):
        """Extract headline/title - HIGH PRIORITY"""
        # Method 1: JSON-LD
        if self.json_data:
            headline = (self.json_data.get('jobTitle', '') or 
                       self.json_data.get('headline', '') or 
                       self.json_data.get('description', ''))
            if headline and len(headline) > 3:
                return headline.strip()
        
        # Method 2: Primary selector
        try:
            element = WebDriverWait(self.driver, 8).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.text-body-medium.break-words"))
            )
            text = element.text.strip()
            if text and len(text) > 3:
                return text
        except:
            pass
        
        # Method 3: Alternative selectors
        selectors = [
            "div.top-card-layout__headline",
            "section.top-card-layout h2",
            "div.ph5 div.text-body-medium",
            "h2.top-card-layout__headline"
        ]
        
        for selector in selectors:
            try:
                element = self.driver.find_element(By.CSS_SELECTOR, selector)
                text = element.text.strip()
                if text and len(text) > 3 and len(text) < 300:
                    return text
            except:
                continue
        
        # Method 4: XPath
        try:
            element = self.driver.find_element(By.XPATH, 
                "//div[contains(@class, 'text-body-medium') and contains(@class, 'break-words')]")
            text = element.text.strip()
            if text and len(text) > 3:
                return text
        except:
            pass
        
        return ""
    
    def extract_location(self):
        """Extract location - HIGH PRIORITY"""
        # Method 1: JSON-LD
        if self.json_data:
            address = self.json_data.get('address', {})
            if isinstance(address, dict):
                loc = (address.get('addressLocality', '') or 
                      address.get('addressRegion', '') or 
                      address.get('addressCountry', ''))
                if loc and len(loc) > 2:
                    return loc.strip()
        
        # Method 2: Find all small text elements and filter
        try:
            elements = self.driver.find_elements(By.CSS_SELECTOR, 
                "span.text-body-small.inline.t-black--light.break-words")
            
            for el in elements:
                text = el.text.strip()
                # Location characteristics: no "connection", no numbers at start, reasonable length
                if (text and len(text) > 3 and len(text) < 100 and 
                    'connection' not in text.lower() and 
                    'follower' not in text.lower() and
                    not text[0].isdigit()):
                    return text
        except:
            pass
        
        # Method 3: Alternative selectors
        selectors = [
            "div.top-card__subline-item",
            "span.top-card__subline-item",
            "div.ph5 span.text-body-small"
        ]
        
        for selector in selectors:
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                for el in elements:
                    text = el.text.strip()
                    if (text and len(text) > 3 and 
                        'connection' not in text.lower() and 
                        not text[0].isdigit()):
                        return text
            except:
                continue
        
        return ""
    
    def extract_current_company(self):
        """Extract current company - MEDIUM PRIORITY"""
        # Method 1: JSON-LD
        if self.json_data:
            works_for = self.json_data.get('worksFor', {})
            if isinstance(works_for, dict):
                company = works_for.get('name', '')
                if company and len(company) > 1:
                    return company.strip()
            elif isinstance(works_for, str) and len(works_for) > 1:
                return works_for.strip()
        
        # Method 2: Extract from headline (most reliable for current company)
        headline = self.extract_headline()
        if headline:
            # Look for " at " pattern
            if ' at ' in headline:
                parts = headline.split(' at ')
                if len(parts) > 1:
                    company = parts[1].split('|')[0].split('·')[0].strip()
                    if company and len(company) > 1 and len(company) < 100:
                        return company
            
            # Look for " @ " pattern
            if ' @ ' in headline:
                parts = headline.split(' @ ')
                if len(parts) > 1:
                    company = parts[1].split('|')[0].split('·')[0].strip()
                    if company and len(company) > 1 and len(company) < 100:
                        return company
        
        # Method 3: Scroll to experience and get first company
        try:
            self.driver.execute_script("window.scrollTo(0, 1200);")
            time.sleep(2)
            
            # Try to find experience section
            selectors = [
                "div#experience ~ div ul.pvs-list li:first-child span[aria-hidden='true']",
                "section[id*='experience'] ul li:first-child span",
            ]
            
            for selector in selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for el in elements:
                        text = el.text.strip()
                        # Company name characteristics: not too long, not a date, has letters
                        if (text and len(text) > 1 and len(text) < 100 and 
                            any(c.isalpha() for c in text) and
                            not text.startswith('20') and
                            'year' not in text.lower() and
                            'month' not in text.lower()):
                            return text
                except:
                    continue
        except:
            pass
        
        return ""
    
    def extract_about(self):
        """Extract about section - MEDIUM PRIORITY"""
        # Method 1: JSON-LD
        if self.json_data:
            about = self.json_data.get('description', '') or self.json_data.get('about', '')
            if about and len(about) > 10:
                return about.strip()[:1000]
        
        # Method 2: Click "Show more" buttons first
        try:
            show_more_buttons = self.driver.find_elements(By.XPATH, 
                "//button[contains(@aria-label, 'more') or contains(text(), 'Show more') or contains(text(), 'See more')]")
            
            for button in show_more_buttons[:2]:
                try:
                    self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                    time.sleep(0.5)
                    self.driver.execute_script("arguments[0].click();", button)
                    time.sleep(1)
                except:
                    continue
        except:
            pass
        
        # Method 3: Primary selectors
        selectors = [
            "div.display-flex.ph5.pv3 span[aria-hidden='true']",
            "section.artdeco-card div.display-flex span[aria-hidden='true']",
            "div.pv-about__summary-text",
            "section.summary div p"
        ]
        
        for selector in selectors:
            try:
                element = self.driver.find_element(By.CSS_SELECTOR, selector)
                text = element.text.strip()
                if text and len(text) > 10:
                    return text[:1000]
            except:
                continue
        
        # Method 4: XPath fallback
        try:
            element = self.driver.find_element(By.XPATH, 
                "//section[contains(@class, 'summary')]//span[@aria-hidden='true']")
            text = element.text.strip()
            if text and len(text) > 10:
                return text[:1000]
        except:
            pass
        
        return ""
    
    def scrape_profile(self, profile_url):
        """Scrape profile - FOCUSED ON 5 CORE FIELDS"""
        try:
            print(f"\n{'='*60}")
            print(f"SCRAPING: {profile_url.split('/')[-2] if '/' in profile_url else profile_url}")
            print(f"{'='*60}")
            
            self.driver.get(profile_url)
            time.sleep(random.uniform(6, 9))
            
            # Check for blocks
            current_url = self.driver.current_url
            if "authwall" in current_url or ("login" in current_url and profile_url not in current_url):
                print("⚠ Blocked - redirected to login")
                return None
            
            profile_data = {
                'url': profile_url,
                'name': '',
                'headline': '',
                'location': '',
                'current_company': '',
                'about': '',
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            # Extract JSON-LD first (most reliable)
            print("⏳ Extracting JSON-LD...")
            self.json_data = self.extract_json_ld()
            if self.json_data:
                print("✓ JSON-LD data found")
            
            # Scroll to load content
            print("⏳ Loading page content...")
            for i in range(4):
                self.driver.execute_script(f"window.scrollTo(0, {(i+1)*400});")
                time.sleep(random.uniform(1, 1.5))
            
            self.driver.execute_script("window.scrollTo(0, 0);")
            time.sleep(2)
            
            # Extract all 5 fields with maximum effort
            print("\n📊 Extracting 5 core fields...")
            
            # FIELD 1: NAME (Critical)
            profile_data['name'] = self.extract_name()
            status = "✓" if profile_data['name'] else "✗"
            print(f"  {status} Name: {profile_data['name'] or 'NOT FOUND'}")
            
            # FIELD 2: HEADLINE (Critical)
            profile_data['headline'] = self.extract_headline()
            status = "✓" if profile_data['headline'] else "✗"
            display = profile_data['headline'][:70] + "..." if len(profile_data['headline']) > 70 else profile_data['headline']
            print(f"  {status} Headline: {display or 'NOT FOUND'}")
            
            # FIELD 3: LOCATION (Critical)
            profile_data['location'] = self.extract_location()
            status = "✓" if profile_data['location'] else "✗"
            print(f"  {status} Location: {profile_data['location'] or 'NOT FOUND'}")
            
            # FIELD 4: CURRENT COMPANY (Important)
            profile_data['current_company'] = self.extract_current_company()
            status = "✓" if profile_data['current_company'] else "✗"
            print(f"  {status} Company: {profile_data['current_company'] or 'NOT FOUND'}")
            
            # FIELD 5: ABOUT (Important)
            profile_data['about'] = self.extract_about()
            status = "✓" if profile_data['about'] else "✗"
            chars = len(profile_data['about']) if profile_data['about'] else 0
            print(f"  {status} About: {chars} chars {'(FOUND)' if chars > 0 else '(NOT FOUND)'}")
            
            self.profiles_data.append(profile_data)
            
            # Calculate success
            filled = sum(1 for k, v in profile_data.items() if v and k not in ['url', 'scraped_at'])
            total = 5
            success_pct = (filled/total)*100
            
            print(f"\n{'✓' if filled >= 4 else '⚠'} RESULT: {filled}/{total} fields ({success_pct:.0f}%)")
            
            return profile_data
            
        except Exception as e:
            print(f"\n✗ ERROR: {e}")
            import traceback
            traceback.print_exc()
            
            profile_data = {
                'url': profile_url, 'name': 'ERROR', 'headline': str(e)[:200],
                'location': '', 'current_company': '', 'about': '',
                'scraped_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            self.profiles_data.append(profile_data)
            return profile_data
    
    def save_to_csv(self, filename='linkedin_profiles_focused.csv'):
        """Save results with detailed statistics"""
        if not self.profiles_data:
            print("\n⚠ No data to save!")
            return
        
        df = pd.DataFrame(self.profiles_data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        
        total = len(self.profiles_data)
        successful = sum(1 for p in self.profiles_data if p['name'] and p['name'] != 'ERROR')
        
        # Calculate per-field success rates
        field_stats = {}
        for field in ['name', 'headline', 'location', 'current_company', 'about']:
            filled = sum(1 for p in self.profiles_data if p.get(field) and p.get(field) != 'ERROR')
            field_stats[field] = (filled, (filled/total)*100 if total > 0 else 0)
        
        print(f"\n{'='*60}")
        print(f"SCRAPING COMPLETE - 5 FOCUSED FIELDS")
        print(f"{'='*60}")
        print(f"File: {filename}")
        print(f"Total Profiles: {total}")
        print(f"Successful: {successful} ({(successful/total)*100:.1f}%)")
        print(f"Failed: {total-successful}")
        print(f"\n{'='*60}")
        print(f"FIELD SUCCESS RATES:")
        print(f"{'='*60}")
        for field, (count, pct) in field_stats.items():
            status = "✓" if pct >= 80 else "⚠" if pct >= 60 else "✗"
            print(f"  {status} {field.replace('_', ' ').title():20s}: {count:2d}/{total} ({pct:5.1f}%)")
        print(f"{'='*60}")
        
        # Overall quality score
        avg_success = sum(pct for _, pct in field_stats.values()) / len(field_stats)
        print(f"\nOverall Quality Score: {avg_success:.1f}%")
        if avg_success >= 85:
            print("🌟 EXCELLENT - High quality data!")
        elif avg_success >= 70:
            print("✓ GOOD - Acceptable quality")
        else:
            print("⚠ FAIR - Consider re-running with login")
        print(f"{'='*60}")
    
    def run(self, profile_urls, max_profiles=20):
        """Main execution"""
        try:
            if not self.setup_driver():
                return
            
            if self.email and self.password:
                login_success = self.login()
                
                if not login_success:
                    print("\n⚠ Automated login failed")
                    print("You can continue without login (limited data)")
                    print("Or press Ctrl+C to exit and try again")
                    time.sleep(3)
            else:
                print("\n⚠ No credentials - limited access")
            
            print(f"\n{'='*60}")
            print(f"FOCUSED SCRAPING SESSION - 5 CORE FIELDS")
            print(f"{'='*60}")
            print(f"Fields: Name, Headline, Location, Company, About")
            print(f"Profiles: {min(len(profile_urls), max_profiles)}")
            print(f"{'='*60}")
            
            for i, url in enumerate(profile_urls[:max_profiles]):
                print(f"\n[{i+1}/{min(len(profile_urls), max_profiles)}]")
                
                if i > 0:
                    delay = random.uniform(12, 20)
                    print(f"⏳ Waiting {delay:.1f}s...")
                    time.sleep(delay)
                
                self.scrape_profile(url)
            
            self.save_to_csv()
            
        except KeyboardInterrupt:
            print("\n\n⚠ INTERRUPTED")
            self.save_to_csv()
        except Exception as e:
            print(f"\n✗ FATAL: {e}")
            import traceback
            traceback.print_exc()
            self.save_to_csv()
        finally:
            if self.driver:
                print("\n⏳ Closing browser...")
                try:
                    self.driver.quit()
                    print("✓ Browser closed")
                except:
                    print("✓ Browser closed (with warnings)")

if __name__ == "__main__":
    print("\n" + "="*60)
    print("FOCUSED LINKEDIN SCRAPER - 5 CORE FIELDS")
    print("Maximum Accuracy on Essential Data")
    print("="*60)
    
    # Load URLs
    try:
        with open('profile_urls.txt', 'r') as f:
            urls = [line.strip() for line in f if line.strip() and line.strip().startswith('http')]
    except FileNotFoundError:
        print("✗ profile_urls.txt not found!")
        exit(1)
    
    if not urls:
        print("✗ No valid URLs found")
        exit(1)
    
    print(f"✓ Loaded {len(urls)} URLs")
    
    # Check credentials
    email = os.getenv('LINKEDIN_EMAIL')
    password = os.getenv('LINKEDIN_PASSWORD')
    
    if not email or not password:
        print("\n⚠ WARNING: No credentials in .env file")
        print("  Some data may be limited")
        time.sleep(2)
    else:
        print(f"✓ Credentials loaded for: {email}")
    
    scraper = FocusedLinkedInScraper()
    scraper.run(urls, max_profiles=20)
