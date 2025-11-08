"""
Interactive Blog Generator
Allows you to type titles and generate articles on the fly
"""

import os
from blog_generator import BlogGenerator

def interactive_mode():
    print("\n" + "="*60)
    print("INTERACTIVE BLOG GENERATOR")
    print("="*60)
    print("\nType article titles (one per line)")
    print("Format: Title | Optional description")
    print("Type 'done' when finished")
    print("Type 'quit' to exit without generating")
    print("="*60)
    
    topics = []
    
    while True:
        try:
            line = input(f"\nArticle {len(topics)+1}: ").strip()
            
            if line.lower() == 'done':
                break
            elif line.lower() == 'quit':
                print("Exiting...")
                return
            elif not line:
                continue
            
            # Parse title and description
            if '|' in line:
                parts = line.split('|', 1)
                title = parts[0].strip()
                description = parts[1].strip()
            else:
                title = line
                description = ""
            
            topics.append((title, description))
            print(f"  ✓ Added: {title}")
            
        except KeyboardInterrupt:
            print("\n\nInterrupted!")
            break
    
    if not topics:
        print("\nNo topics entered!")
        return
    
    print(f"\n{'='*60}")
    print(f"GENERATING {len(topics)} ARTICLES")
    print(f"{'='*60}")
    
    try:
        generator = BlogGenerator()
        
        generated = []
        failed = []
        
        for i, (title, description) in enumerate(topics, 1):
            print(f"\n[{i}/{len(topics)}]")
            
            content = generator.generate_article(title, description)
            
            if content:
                filepath = generator.save_article(title, content)
                if filepath:
                    generated.append((title, filepath))
                else:
                    failed.append(title)
            else:
                failed.append(title)
            
            # Small delay
            if i < len(topics):
                import time
                time.sleep(2)
        
        # Summary
        print(f"\n{'='*60}")
        print(f"COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Generated: {len(generated)}")
        print(f"✗ Failed: {len(failed)}")
        
        if generated:
            print(f"\nGenerated:")
            for title, filepath in generated:
                print(f"  ✓ {title} → {filepath}")
        
        if failed:
            print(f"\nFailed:")
            for title in failed:
                print(f"  ✗ {title}")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

if __name__ == "__main__":
    interactive_mode()
