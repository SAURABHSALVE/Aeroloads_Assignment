"""
Setup script for both projects
Helps create .env files and install dependencies
"""

import os
import subprocess
import sys

def print_header(text):
    print("\n" + "="*60)
    print(text)
    print("="*60)

def setup_linkedin_scraper():
    print_header("SETTING UP LINKEDIN SCRAPER")
    
    os.chdir("linkedin_scraper")
    
    # Install dependencies
    print("\n⏳ Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✓ Dependencies installed")
    except:
        print("✗ Failed to install dependencies")
        return False
    
    # Create .env if it doesn't exist
    if not os.path.exists(".env"):
        print("\n📝 Creating .env file...")
        email = input("Enter your LinkedIn email: ").strip()
        password = input("Enter your LinkedIn password: ").strip()
        
        with open(".env", "w") as f:
            f.write(f"LINKEDIN_EMAIL={email}\n")
            f.write(f"LINKEDIN_PASSWORD={password}\n")
        
        print("✓ .env file created")
    else:
        print("✓ .env file already exists")
    
    os.chdir("..")
    return True

def setup_blog_generator():
    print_header("SETTING UP BLOG GENERATOR")
    
    os.chdir("blog_generator")
    
    # Install dependencies
    print("\n⏳ Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✓ Dependencies installed")
    except:
        print("✗ Failed to install dependencies")
        return False
    
    # Create .env if it doesn't exist
    if not os.path.exists(".env"):
        print("\n📝 Creating .env file...")
        api_key = input("Enter your OpenAI API key: ").strip()
        
        with open(".env", "w") as f:
            f.write(f"OPENAI_API_KEY={api_key}\n")
        
        print("✓ .env file created")
    else:
        print("✓ .env file already exists")
    
    os.chdir("..")
    return True

def main():
    print_header("SETUP SCRIPT FOR BOTH PROJECTS")
    
    print("\nThis script will:")
    print("1. Install dependencies for both projects")
    print("2. Help you create .env files")
    print("\nPress Ctrl+C to cancel at any time")
    
    input("\nPress Enter to continue...")
    
    # Setup LinkedIn Scraper
    print("\n" + "="*60)
    print("PROJECT 1: LINKEDIN SCRAPER")
    print("="*60)
    
    choice = input("\nSetup LinkedIn Scraper? (y/n): ").strip().lower()
    if choice == 'y':
        if setup_linkedin_scraper():
            print("\n✓ LinkedIn Scraper setup complete!")
        else:
            print("\n✗ LinkedIn Scraper setup failed")
    else:
        print("Skipped LinkedIn Scraper")
    
    # Setup Blog Generator
    print("\n" + "="*60)
    print("PROJECT 2: BLOG GENERATOR")
    print("="*60)
    
    choice = input("\nSetup Blog Generator? (y/n): ").strip().lower()
    if choice == 'y':
        if setup_blog_generator():
            print("\n✓ Blog Generator setup complete!")
        else:
            print("\n✗ Blog Generator setup failed")
    else:
        print("Skipped Blog Generator")
    
    # Final instructions
    print_header("SETUP COMPLETE!")
    
    print("\n📚 Next Steps:")
    print("\nFor LinkedIn Scraper:")
    print("  cd linkedin_scraper")
    print("  python linkedin_scraper_perfect.py")
    
    print("\nFor Blog Generator:")
    print("  cd blog_generator")
    print("  python test_generator.py")
    print("  python blog_generator.py")
    
    print("\n📖 Documentation:")
    print("  - Main README: README.md")
    print("  - LinkedIn Scraper: linkedin_scraper/README.md")
    print("  - Blog Generator: blog_generator/README.md")
    
    print("\n" + "="*60)
    print("Happy coding! 🚀")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
