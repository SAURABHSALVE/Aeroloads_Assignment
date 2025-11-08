# AI Blog Generator

Generate programming articles automatically using OpenAI GPT-3.5-turbo API.

## Features

- 🤖 AI-powered article generation using OpenAI
- 📝 Generates well-structured, comprehensive articles
- 💻 Includes code examples and best practices
- 📁 Saves articles as Markdown files in `/blog` directory
- 🎯 Two modes: Batch generation and Interactive
- ⚡ Rate limiting to avoid API throttling

## Setup

### 1. Install Dependencies

```bash
cd blog_generator
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key

Create a `.env` file:

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

Get your API key from: https://platform.openai.com/api-keys

### 3. Prepare Topics

Edit `blog_topics.txt` with your article titles:

```
Python Decorators Explained | A comprehensive guide to decorators
Understanding JavaScript Closures | Deep dive into closures
REST API Best Practices | Guidelines for designing REST APIs
```

Format: `Title | Optional description`

## Usage

### Method 1: Batch Generation (Recommended)

Generate all articles from `blog_topics.txt`:

```bash
python blog_generator.py
```

This will:
- Read all topics from `blog_topics.txt`
- Generate articles using OpenAI API
- Save them to `blog/` directory
- Show progress and summary

### Method 2: Interactive Mode

Type titles interactively:

```bash
python interactive_generator.py
```

Then type your titles:
```
Article 1: Python Decorators Explained
Article 2: JavaScript Closures | With practical examples
Article 3: Docker Tutorial
done
```

## Output

Articles are saved in `blog/` directory as Markdown files:

```
blog/
├── python-decorators-explained.md
├── understanding-javascript-closures.md
├── rest-api-best-practices.md
└── ...
```

Each article includes:
- Metadata (title, date, author, tags)
- Introduction
- Main content with code examples
- Best practices
- Common pitfalls
- Conclusion

## Article Structure

Generated articles follow this structure:

1. **Introduction** - Hook the reader
2. **Main Content** - Detailed explanation with examples
3. **Code Examples** - Practical, working code
4. **Best Practices** - Professional tips
5. **Common Pitfalls** - What to avoid
6. **Conclusion** - Key takeaways

## Configuration

### Customize Generation

Edit `blog_generator.py`:

```python
# Change model
model="gpt-4"  # For better quality (costs more)

# Adjust article length
max_tokens=3000  # Longer articles

# Change creativity
temperature=0.8  # More creative (0.0-1.0)

# Delay between requests
delay=3  # 3 seconds
```

### Article Topics

Edit `blog_topics.txt`:

```
# Format: Title | Description (optional)
# Lines starting with # are ignored

Your Article Title | Optional description
Another Article | More details here
```

## Cost Estimation

Using GPT-3.5-turbo:
- ~$0.002 per article (2500 tokens)
- 10 articles ≈ $0.02
- Very affordable!

Using GPT-4:
- ~$0.05 per article
- 10 articles ≈ $0.50

## Examples

### Example 1: Generate 10 Articles

```bash
python blog_generator.py
```

Output:
```
✓ Loaded 10 topics
[1/10] Generating: Python Decorators Explained
✓ Generated 1250 characters
✓ Saved to: blog/python-decorators-explained.md
...
✓ Generated: 10
✗ Failed: 0
```

### Example 2: Interactive Mode

```bash
python interactive_generator.py
```

```
Article 1: Understanding Async/Await
  ✓ Added: Understanding Async/Await
Article 2: SQL Optimization Tips | Performance tuning guide
  ✓ Added: SQL Optimization Tips
Article 3: done

Generating 2 articles...
```

## Troubleshooting

### Error: "OpenAI API key not found"

**Solution:** Create `.env` file with your API key:
```bash
OPENAI_API_KEY=sk-...
```

### Error: "Rate limit exceeded"

**Solution:** Increase delay between requests:
```python
generator.generate_all(delay=5)  # 5 seconds
```

### Error: "Invalid API key"

**Solution:** 
1. Check your API key is correct
2. Verify it's active at https://platform.openai.com/api-keys
3. Ensure you have credits available

### Articles are too short

**Solution:** Increase `max_tokens`:
```python
max_tokens=3500  # Longer articles
```

### Articles lack code examples

**Solution:** Add more specific descriptions:
```
Python Decorators | Include practical examples with @decorator syntax
```

## Tips for Better Articles

1. **Be Specific in Descriptions**
   ```
   Good: Python Decorators | Explain @property, @staticmethod with examples
   Bad: Python Decorators
   ```

2. **Use Clear Titles**
   ```
   Good: Understanding JavaScript Closures
   Bad: Closures
   ```

3. **Add Context**
   ```
   Docker Tutorial | For beginners, include installation and first container
   ```

4. **Review Generated Content**
   - AI-generated content should be reviewed
   - Check code examples work
   - Verify technical accuracy

## File Structure

```
blog_generator/
├── blog_generator.py          # Main generator
├── interactive_generator.py   # Interactive mode
├── blog_topics.txt           # Your topics
├── requirements.txt          # Dependencies
├── .env                      # API key (create this)
├── .env.example             # Template
├── README.md                # This file
└── blog/                    # Generated articles
    ├── article-1.md
    ├── article-2.md
    └── ...
```

## Advanced Usage

### Generate Single Article

```python
from blog_generator import BlogGenerator

generator = BlogGenerator()
content = generator.generate_article(
    "Python Type Hints",
    "Comprehensive guide with examples"
)
generator.save_article("Python Type Hints", content)
```

### Custom Prompt

Edit the prompt in `blog_generator.py`:

```python
prompt = f"""Write a {style} article about: "{title}"

Focus on:
- {focus_area_1}
- {focus_area_2}

Target audience: {audience}
"""
```

## API Usage

The generator uses OpenAI's Chat Completions API:

```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are an expert..."},
        {"role": "user", "content": prompt}
    ],
    max_tokens=2500,
    temperature=0.7
)
```

## Best Practices

1. **Start Small** - Generate 2-3 articles first to test
2. **Review Output** - Always review AI-generated content
3. **Add Personal Touch** - Edit articles to add your voice
4. **Check Code** - Verify code examples actually work
5. **Monitor Costs** - Track API usage on OpenAI dashboard

## License

MIT License - Use freely for your projects!

## Credits

- Powered by OpenAI GPT-3.5-turbo
- Built with Python and OpenAI Python SDK

## Support

For issues or questions:
1. Check this README
2. Review error messages
3. Check OpenAI API status
4. Verify API key and credits

---

Happy blogging! 🚀
