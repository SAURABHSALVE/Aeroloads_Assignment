"""
Test script to verify blog generator works
Generates 1 test article
"""

import os
from blog_generator import BlogGenerator

def test_single_article():
    print("\n" + "="*60)
    print("TESTING BLOG GENERATOR")
    print("="*60)
    
    # Check API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("\n✗ OPENAI_API_KEY not found in .env file")
        print("\nCreate .env file with:")
        print("OPENAI_API_KEY=sk-your-key-here")
        return False
    
    print(f"✓ API key found: {api_key[:20]}...")
    
    try:
        # Create generator
        generator = BlogGenerator()
        print("✓ Generator initialized")
        
        # Generate test article
        print("\n" + "="*60)
        print("GENERATING TEST ARTICLE")
        print("="*60)
        
        title = "Python List Comprehensions"
        description = "Quick guide with practical examples"
        
        content = generator.generate_article(title, description)
        
        if not content:
            print("✗ Failed to generate content")
            return False
        
        print(f"✓ Generated {len(content)} characters")
        
        # Save article
        filepath = generator.save_article(title, content)
        
        if not filepath:
            print("✗ Failed to save article")
            return False
        
        print(f"✓ Saved to: {filepath}")
        
        # Verify file exists
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                saved_content = f.read()
            
            print(f"✓ File verified: {len(saved_content)} characters")
            
            # Show preview
            print("\n" + "="*60)
            print("ARTICLE PREVIEW")
            print("="*60)
            lines = saved_content.split('\n')
            for line in lines[:20]:
                print(line)
            print("...")
            print(f"\n(Showing first 20 lines of {len(lines)} total)")
            
            print("\n" + "="*60)
            print("✓ TEST PASSED!")
            print("="*60)
            print(f"\nYour blog generator is working correctly!")
            print(f"Generated article saved to: {filepath}")
            print(f"\nYou can now:")
            print(f"1. Run: python blog_generator.py")
            print(f"2. Or: python interactive_generator.py")
            
            return True
        else:
            print("✗ File not found after saving")
            return False
        
    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    success = test_single_article()
    
    if not success:
        print("\n" + "="*60)
        print("TROUBLESHOOTING")
        print("="*60)
        print("\n1. Make sure you have .env file with OPENAI_API_KEY")
        print("2. Verify your API key is valid")
        print("3. Check you have OpenAI credits")
        print("4. Run: pip install -r requirements.txt")
