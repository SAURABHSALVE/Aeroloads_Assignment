"""
AI Blog Generator using OpenAI API
Generates programming articles from topic titles
"""

import os
import time
from datetime import datetime
try:
    from openai import OpenAI
except ImportError:
    print("Error: openai package not installed or wrong version")
    print("Run: pip install --upgrade openai")
    exit(1)
from dotenv import load_dotenv

load_dotenv()

class BlogGenerator:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY in .env file")
        
        try:
            self.client = OpenAI(api_key=self.api_key)
        except TypeError as e:
            print(f"\n✗ OpenAI client initialization error: {e}")
            print("\nTrying to fix by upgrading openai package...")
            print("Run: pip install --upgrade openai")
            raise
        
        self.blog_dir = "blog"
        
        # Create blog directory if it doesn't exist
        if not os.path.exists(self.blog_dir):
            os.makedirs(self.blog_dir)
            print(f"✓ Created {self.blog_dir}/ directory")
    
    def generate_article(self, title, description=""):
        """Generate a single article using OpenAI API"""
        
        prompt = f"""Write a comprehensive, well-structured programming article about: "{title}"

{f'Additional context: {description}' if description else ''}

Requirements:
- Write in a professional, engaging tone
- Include practical code examples where relevant
- Use clear headings and subheadings
- Aim for 800-1200 words
- Include an introduction and conclusion
- Add practical tips and best practices
- Format code blocks with proper syntax

Structure:
1. Introduction (hook the reader)
2. Main content with examples
3. Best practices
4. Common pitfalls to avoid
5. Conclusion with key takeaways

Write the article in Markdown format."""

        try:
            print(f"\n⏳ Generating article: {title}")
            
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert technical writer specializing in programming tutorials and articles. You write clear, engaging, and informative content with practical examples."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2500,
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            
            print(f"✓ Generated {len(content)} characters")
            return content
            
        except Exception as e:
            print(f"✗ Error generating article: {e}")
            return None
    
    def save_article(self, title, content):
        """Save article to markdown file"""
        
        # Create filename from title
        filename = title.lower()
        filename = filename.replace(" ", "-")
        filename = "".join(c for c in filename if c.isalnum() or c == "-")
        filename = f"{filename}.md"
        
        filepath = os.path.join(self.blog_dir, filename)
        
        # Add metadata header
        metadata = f"""---
title: {title}
date: {datetime.now().strftime('%Y-%m-%d')}
author: AI Blog Generator
tags: programming, tutorial
---

"""
        
        full_content = metadata + content
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(full_content)
            
            print(f"✓ Saved to: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"✗ Error saving article: {e}")
            return None
    
    def load_topics(self, filename='blog_topics.txt'):
        """Load topics from file"""
        topics = []
        
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    
                    # Skip empty lines and comments
                    if not line or line.startswith('#'):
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
            
            print(f"✓ Loaded {len(topics)} topics from {filename}")
            return topics
            
        except FileNotFoundError:
            print(f"✗ File not found: {filename}")
            return []
        except Exception as e:
            print(f"✗ Error loading topics: {e}")
            return []
    
    def generate_all(self, topics_file='blog_topics.txt', max_articles=10, delay=2):
        """Generate all articles from topics file"""
        
        topics = self.load_topics(topics_file)
        
        if not topics:
            print("No topics to generate!")
            return
        
        # Limit to max_articles
        topics = topics[:max_articles]
        
        print(f"\n{'='*60}")
        print(f"GENERATING {len(topics)} ARTICLES")
        print(f"{'='*60}")
        
        generated = []
        failed = []
        
        for i, (title, description) in enumerate(topics, 1):
            print(f"\n[{i}/{len(topics)}]")
            
            # Generate article
            content = self.generate_article(title, description)
            
            if content:
                # Save article
                filepath = self.save_article(title, content)
                
                if filepath:
                    generated.append((title, filepath))
                else:
                    failed.append(title)
            else:
                failed.append(title)
            
            # Delay between requests to avoid rate limits
            if i < len(topics):
                print(f"⏳ Waiting {delay}s before next article...")
                time.sleep(delay)
        
        # Print summary
        print(f"\n{'='*60}")
        print(f"GENERATION COMPLETE")
        print(f"{'='*60}")
        print(f"✓ Generated: {len(generated)}")
        print(f"✗ Failed: {len(failed)}")
        
        if generated:
            print(f"\nGenerated articles:")
            for title, filepath in generated:
                print(f"  ✓ {title}")
                print(f"    → {filepath}")
        
        if failed:
            print(f"\nFailed articles:")
            for title in failed:
                print(f"  ✗ {title}")
        
        print(f"\n{'='*60}")
        print(f"All articles saved in: {self.blog_dir}/")
        print(f"{'='*60}")

def main():
    print("\n" + "="*60)
    print("AI BLOG GENERATOR")
    print("Using OpenAI GPT-3.5-turbo")
    print("="*60)
    
    try:
        generator = BlogGenerator()
        
        # Check if API key is set
        if not generator.api_key:
            print("\n✗ OpenAI API key not found!")
            print("Please set OPENAI_API_KEY in .env file")
            return
        
        print(f"✓ OpenAI API key loaded")
        
        # Generate all articles
        generator.generate_all(
            topics_file='blog_topics.txt',
            max_articles=10,
            delay=2  # 2 seconds between requests
        )
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
