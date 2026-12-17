import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin

# Website details
BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}

# Function to scrape quotes from all pages
def scrape_quotes():

    url = BASE_URL + "/"
    quotes = []

    print("\nStarting Web Scraper...")
    print("Fetching quotes from website...\n")

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            quote_elements = soup.select("div.quote")

            for item in quote_elements:

                text_element = item.select_one("span.text")
                author_element = item.select_one("small.author")

                if text_element and author_element:

                    quote_text = text_element.get_text(strip=True)
                    author_name = author_element.get_text(strip=True)

                    tag_elements = item.select("a.tag")

                    tags = [
                        tag.get_text(strip=True)
                        for tag in tag_elements
                    ]

                    quote_data = {
                        "text": quote_text,
                        "author": author_name,
                        "tags": tags
                    }

                    quotes.append(quote_data)

            print("Page scraped successfully!")

            # Find next page
            next_button = soup.select_one("li.next a")

            if next_button:
                url = urljoin(BASE_URL, next_button["href"])
                time.sleep(1)

            else:
                url = None

        except requests.exceptions.RequestException as error:

            print("\nWebsite connection error:", error)
            break

        except Exception as error:

            print("\nSomething went wrong:", error)
            break

    return quotes


# Function to save quotes in JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nQuotes saved successfully in quotes.json")


# Function to save quotes in TXT file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for index, quote in enumerate(quotes, start=1):

            file.write(f"Quote {index}\n")
            file.write("Text: " + quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 60 + "\n")

    print("Quotes saved successfully in quotes.txt")


# Function to display summary
def display_summary(quotes):

    if not quotes:
        print("\nNo quotes were collected.")
        return

    authors = []
    all_tags = []

    for quote in quotes:

        authors.append(quote["author"])
        all_tags.extend(quote["tags"])

    author_count = Counter(authors)
    tag_count = Counter(all_tags)

    most_quoted_author = author_count.most_common(1)
    most_common_tag = tag_count.most_common(1)

    print("\n========== SCRAPING SUMMARY ==========")

    print("Total Quotes Collected:", len(quotes))

    if most_quoted_author:
        print(
            "Most Quoted Author:",
            most_quoted_author[0][0]
        )

    if most_common_tag:
        print(
            "Most Common Tag:",
            most_common_tag[0][0]
        )

    print("======================================")


# Main function
def main():

    print("===================================")
    print("   WEB SCRAPER FOR QUOTES")
    print("===================================")

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)

        save_text(quotes)

        display_summary(quotes)

        print("\nProject Completed Successfully!")

    else:

        print("\nNo data collected. Please try again.")


# Program execution
if __name__ == "__main__":
    main()