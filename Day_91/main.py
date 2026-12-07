
import requests
from bs4 import BeautifulSoup
import csv


# Example 1: Website URL

url = "https://quotes.toscrape.com/"


# Example 2: Send HTTP request

headers = {
    "User-Agent": "PythonLearningProject/1.0"
}

try:
    response = requests.get(
        url,
        headers=headers,
        timeout=10
    )

    response.raise_for_status()


    # Example 3: Parse HTML

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )


    # Example 4: Extract website title

    print("Website Title:", soup.title.text)


    # Example 5: Find all quotes

    quotes = soup.find_all("div", class_="quote")

    print("\nTotal Quotes:", len(quotes))


    # Example 6: Extract quote and author

    scraped_data = []

    for quote in quotes:

        text = quote.find(
            "span",
            class_="text"
        )

        author = quote.find(
            "small",
            class_="author"
        )

        tags = quote.find_all(
            "a",
            class_="tag"
        )

        if text and author:

            tag_names = [
                tag.text for tag in tags
            ]

            record = {
                "Quote": text.text,
                "Author": author.text,
                "Tags": ", ".join(tag_names)
            }

            scraped_data.append(record)

            print("\nQuote:", record["Quote"])
            print("Author:", record["Author"])
            print("Tags:", record["Tags"])


    # Example 7: Save data to CSV

    with open(
        "scraped_quotes.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Quote", "Author", "Tags"]
        )

        writer.writeheader()
        writer.writerows(scraped_data)

    print("\nScraping completed!")
    print("Data saved to scraped_quotes.csv")


except requests.exceptions.RequestException as error:
    print("Website request error:", error)

except Exception as error:
    print("Unexpected error:", error)
