import os
import requests
from bs4 import BeautifulSoup
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# we scrape Hacker News because it's a clean, simple site
# and it has a lot of tech/AI news which is relevant
URL = "https://news.ycombinator.com/"

def scrape_headlines():
    print("Scraping headlines from Hacker News...")

    # send a request to the website and get the HTML back
    response = requests.get(URL)

    # check if the request worked (200 means success)
    if response.status_code != 200:
        print(f"Failed to fetch page. Status code: {response.status_code}")
        return []

    # parse the HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # find all the headline elements on the page
    # on Hacker News each headline has the class "titleline"
    headline_elements = soup.find_all("span", class_="titleline")

    headlines = []
    for element in headline_elements:
        # get just the text of the headline link
        link = element.find("a")
        if link:
            headlines.append(link.text)

    print(f"Found {len(headlines)} headlines\n")
    return headlines


def summarize_with_ai(headlines):
    print("Sending headlines to OpenAI for analysis...")

    # join all headlines into one block of text
    headlines_text = "\n".join([f"- {h}" for h in headlines])

    prompt = f"""
Here are today's top headlines from Hacker News:

{headlines_text}

Please do the following:
1. Identify the 3 main themes or topics in these headlines
2. Write a short 2-3 sentence summary of what's trending today
3. Pick the single most interesting headline and explain why

Keep your response concise and easy to read.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )

    return response.choices[0].message.content.strip()


def save_results(headlines, summary):
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write("=== SCRAPED HEADLINES ===\n\n")
        for h in headlines:
            f.write(f"- {h}\n")
        f.write("\n=== AI SUMMARY ===\n\n")
        f.write(summary)
    print("\nResults saved to results.txt")


def main():
    print("=== News Scraper + AI Summarizer ===\n")

    # step 1: scrape the headlines
    headlines = scrape_headlines()

    if not headlines:
        print("No headlines found, exiting.")
        return

    # print the headlines
    print("Headlines found:")
    for i, headline in enumerate(headlines[:10], 1):
        print(f"  {i}. {headline}")

    print()

    # step 2: send to openai for analysis
    summary = summarize_with_ai(headlines[:20])

    # step 3: print and save the results
    print("=== AI Analysis ===")
    print(summary)

    save_results(headlines, summary)


main()
