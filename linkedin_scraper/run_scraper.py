#!/usr/bin/env python3
"""
Interactive LinkedIn Scraper Launcher
Helps you choose the right scraper version and configure settings
"""

import os
import sys
from dotenv import load_dotenv

def print_header():
    print("\n" + "="*70)
    print(" "*20 + "LINKEDIN SCRAPER LAUNCHER")
    print("="*70)

def check_setup():
    """Check if everything is set up correctly"""
    issues = []
    
    # Check .env file
    if not os.path.exists('.env'):
        issues.append("❌ .env file not found")
    else:
        load_dotenv()
        email = os.getenv('LINKEDIN_EMAIL')
        password = os.getenv('LINKEDIN_PASSWORD')
        
        if not email or not password:
            issues.append("❌ Credentials not set in .env file")
        else:
            print(f"✓ Credentials found for: {email}")
    
    # Check profile URLs
    if not os.path.exists('profile_urls.txt'):
        issues.append("❌ profile_urls.txt not found")
    else:
        with open('profile_urls.txt', 'r') as f:
            urls = [line.strip() for line in f if line.strip() and line.strip().startswith('http')]
        
        if not urls:
            issues.append("❌ No valid URLs in profile_urls.txt")
        else:
            print(f"✓ Found {len(urls)} profile URLs")
    
    # Check dependencies
    try:
        import selenium
        import pandas
        import undetected_chromedriver
        print("✓ All dependencies installed")
    except ImportError as e:
        issues.append(f"❌ Missing dependency: {e.name}")
    
    return issues

def show_menu():
    """Show scraper selection menu"""
    print("\n" + "-"*70)
    print("SELECT SCRAPER VERSION:")
    print("-"*70)
    print("\n1. Basic Scraper (linkedin_scraper.py)")
    print("   - Simple and fast")
    print("   - Success rate: ~40%")
    print("   - Good for: Quick testing")
    
    print("\n2. Undetected Scraper (linkedin_scraper_undetected.py)")
    print("   - Better anti-detection")
    print("   - Success rate: ~50%")
    print("   - Good for: Basic stealth")
    
    print("\n3. Improved V2 Scraper (linkedin_scraper_v2.py) ⭐ RECOMMENDED")
    print("   - Multiple selector fallbacks")
    print("   - Success rate: ~70%")
    print("   - Good for: Best balance of speed and accuracy")
    
    print("\n4. Advanced Scraper (linkedin_scraper_advanced.py) ⭐⭐ BEST")
    print("   - Maximum stealth and data extraction")
    print("   - Success rate: ~80%")
    print("   - Good for: Maximum data quality (slower)")
    
    print("\n5. View Comparison Guide")
    print("6. Quick Start Guide")
    print("7. Exit")
    print("\n" + "-"*70)

def run_scraper(script_name):
    """Run the selected scraper"""
    print(f"\n🚀 Launching {script_name}...")
    print("="*70)
    print("\nTIPS:")
    print("- Watch the browser window")
    print("- Complete any verification LinkedIn asks for")
    print("- Press Ctrl+C to stop early (data will be saved)")
    print("\n" + "="*70)
    
    input("\nPress Enter to start scraping...")
    
    os.system(f"python {script_name}")

def show_comparison():
    """Show comparison guide"""
    if os.path.exists('COMPARISON.md'):
        with open('COMPARISON.md', 'r') as f:
            print("\n" + f.read())
    else:
        print("\n❌ COMPARISON.md not found")
    
    input("\nPress Enter to continue...")

def show_quick_start():
    """Show quick start guide"""
    if os.path.exists('QUICK_START.md'):
        with open('QUICK_START.md', 'r') as f:
            print("\n" + f.read())
    else:
        print("\n❌ QUICK_START.md not found")
    
    input("\nPress Enter to continue...")

def setup_wizard():
    """Help user set up the scraper"""
    print("\n" + "="*70)
    print("SETUP WIZARD")
    print("="*70)
    
    # Create .env file
    if not os.path.exists('.env'):
        print("\n📝 Let's create your .env file...")
        email = input("Enter your LinkedIn email: ").strip()
        password = input("Enter your LinkedIn password: ").strip()
        
        with open('.env', 'w') as f:
            f.write(f"LINKEDIN_EMAIL={email}\n")
            f.write(f"LINKEDIN_PASSWORD={password}\n")
        
        print("✓ .env file created!")
    else:
        print("\n✓ .env file already exists")
    
    # Check profile URLs
    if not os.path.exists('profile_urls.txt'):
        print("\n⚠ profile_urls.txt not found")
        print("Creating sample file...")
        
        with open('profile_urls.txt', 'w') as f:
            f.write("https://www.linkedin.com/in/williamhgates/\n")
            f.write("https://www.linkedin.com/in/jeffweiner08/\n")
            f.write("https://www.linkedin.com/in/satyanadella/\n")
        
        print("✓ Created profile_urls.txt with sample URLs")
        print("  Edit this file to add your own URLs")
    
    print("\n✓ Setup complete!")
    input("\nPress Enter to continue...")

def main():
    """Main program loop"""
    while True:
        print_header()
        
        # Check setup
        print("\n🔍 Checking setup...")
        issues = check_setup()
        
        if issues:
            print("\n⚠ SETUP ISSUES FOUND:")
            for issue in issues:
                print(f"  {issue}")
            
            print("\n" + "-"*70)
            choice = input("\nRun setup wizard? (y/n): ").strip().lower()
            if choice == 'y':
                setup_wizard()
                continue
            else:
                print("\n❌ Please fix the issues above before continuing")
                sys.exit(1)
        
        # Show menu
        show_menu()
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            run_scraper('linkedin_scraper.py')
        elif choice == '2':
            run_scraper('linkedin_scraper_undetected.py')
        elif choice == '3':
            run_scraper('linkedin_scraper_v2.py')
        elif choice == '4':
            run_scraper('linkedin_scraper_advanced.py')
        elif choice == '5':
            show_comparison()
        elif choice == '6':
            show_quick_start()
        elif choice == '7':
            print("\n👋 Goodbye!")
            sys.exit(0)
        else:
            print("\n❌ Invalid choice. Please try again.")
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
        sys.exit(0)
