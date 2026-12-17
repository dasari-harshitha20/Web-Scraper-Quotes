# Project 04: Web Scraper for Headlines & Quotes

## Project Overview
This project is a Python web scraper that collects practice quotes from [Quotes to Scrape](https://quotes.toscrape.com/). It uses the `requests` library to fetch web pages and `BeautifulSoup` to extract quote text, author names, and tags.

The collected information is saved in both JSON and readable text files.

## Objectives
- Learn how to send HTTP requests using Python.
- Understand and inspect basic HTML structure.
- Extract information using BeautifulSoup CSS selectors.
- Handle multiple pages politely.
- Save collected data in JSON and TXT formats.
- Display a summary of the collected information.

## Tools and Libraries
- Python 3
- `requests`
- `beautifulsoup4`
- `json` (Python standard library)
- `time` (Python standard library)
- `collections.Counter` (Python standard library)
- `urllib.parse` (Python standard library)

Install the required external libraries with:

```bash
pip install requests beautifulsoup4
```

## Project Files
| File | Description |
|---|---|
| `scraper.py` | Main Python program that fetches and extracts quotes |
| `quotes.json` | Stores the collected quotes in JSON format |
| `quotes.txt` | Stores the collected quotes in readable text format |
| `README.md` | Project documentation |

## How the Program Works
1. The program starts from `https://quotes.toscrape.com/`.
2. It sends an HTTP GET request with a descriptive User-Agent header and a timeout.
3. It checks the response and parses the HTML using BeautifulSoup.
4. It selects each quote using `div.quote`.
5. It extracts the quote text, author, and tags, and stores them in a Python dictionary.
6. It follows the Next link to scrape additional pages.
7. It waits one second between page requests.
8. It saves the collected data to `quotes.json` and `quotes.txt`.
9. It prints the total number of quotes, the most quoted author, and the most common tag.

## How to Run
1. Open the `Project04` folder in Visual Studio Code.
2. Make sure `scraper.py` is saved in that folder.
3. Open the VS Code terminal.
4. Install the required libraries:

   ```bash
   pip install requests beautifulsoup4
   ```

5. Run the program:

   ```bash
   python scraper.py
   ```

6. After a successful run, check the folder for `quotes.json` and `quotes.txt`.

## Output
- `quotes.json` contains a list of quote records. Each record includes `text`, `author`, and `tags`.
- `quotes.txt` contains the same information in a readable format.
- The terminal displays a summary of the scraped data.

## Responsible Scraping Rules
- This project uses `quotes.toscrape.com`, a website provided for practising web scraping.
- The program uses a request timeout.
- It waits one second between page requests to avoid sending requests too quickly.
- It does not access pages behind a login or collect personal data.

## Error Handling
The program handles request-related errors and displays an error message if a page cannot be fetched. It also checks that the quote text and author elements exist before extracting their text.

## Testing
After running the program, verify that:
- The terminal reports successful page scraping.
- `quotes.json` is created and contains quote records.
- `quotes.txt` is created and contains readable quote records.
- The summary is displayed in the terminal.

## Conclusion
This project demonstrates the basics of web scraping with Python. It provides practical experience with HTTP requests, HTML parsing, CSS selectors, pagination, polite request delays, error handling, and saving structured data to files.
