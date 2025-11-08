# Quick Start Guide

## 3-Step Setup

### Step 1: Install Dependencies
```bash
cd blog_generator
pip install -r requirements.txt
```

### Step 2: Add Your OpenAI API Key
Create `.env` file:
```bash
OPENAI_API_KEY=sk-your-key-here
```

Get your key from: https://platform.openai.com/api-keys

### Step 3: Generate Articles

**Option A: Use provided topics (easiest)**
```bash
python blog_generator.py
```

**Option B: Type your own topics**
```bash
python interactive_generator.py
```

Then type:
```
Article 1: Python Decorators Explained
Article 2: JavaScript Closures | With examples
Article 3: Docker Tutorial
done
```

## That's It!

Articles will be saved in `blog/` directory as Markdown files.

## Example Output

```
blog/
├── python-decorators-explained.md
├── javascript-closures.md
└── docker-tutorial.md
```

Each article includes:
- Introduction
- Code examples
- Best practices
- Conclusion

## Cost

Using GPT-3.5-turbo:
- ~$0.002 per article
- 10 articles ≈ $0.02 (very cheap!)

## Tips

1. **Edit topics** in `blog_topics.txt` before generating
2. **Add descriptions** for better articles: `Title | Description`
3. **Review output** - AI content should be reviewed
4. **Check code examples** - Verify they work

## Troubleshooting

**"API key not found"**
→ Create `.env` file with your key

**"Rate limit exceeded"**
→ Increase delay: Edit `blog_generator.py`, change `delay=2` to `delay=5`

**Articles too short**
→ Edit `blog_generator.py`, change `max_tokens=2500` to `max_tokens=3500`

---

Need help? Read the full [README.md](README.md)
