# News Scraper + AI Summarizer

A Python script that scrapes the latest headlines from Hacker News and uses OpenAI to identify the main trends and summarize what's happening in tech today.

I built this to learn web scraping and to combine it with AI — instead of just collecting data, the script actually makes sense of it.

## What it does

1. Sends a request to Hacker News and downloads the HTML
2. Parses the HTML to extract all the headlines
3. Sends the headlines to GPT and asks it to find themes and summarize
4. Prints the analysis and saves everything to a results.txt file

## How to run it

1. Install requirements:
```
pip install -r requirements.txt
```

2. Set your OpenAI API key:
```
export OPENAI_API_KEY="your-key-here"
```

3. Run it:
```
python news_scraper.py
```

## Example output

```
Scraping headlines from Hacker News...
Found 30 headlines

Headlines found:
  1. OpenAI releases new reasoning model
  2. Rust is now the second language in the Linux kernel
  ...

=== AI Analysis ===
Main themes today: AI model releases, systems programming, startup funding...

Results saved to results.txt
```

## Stack

- Python
- requests (for fetching web pages)
- BeautifulSoup4 (for parsing HTML)
- OpenAI API (gpt-4o-mini)

## Notes

The site being scraped is Hacker News (news.ycombinator.com) which is a public site. The HTML structure could change in the future which might break the scraper — that's a normal challenge with web scraping.
