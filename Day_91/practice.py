
import requests
import csv

from bs4 import BeautifulSoup


URL = "https://quotes.toscrape.com/"

HEADERS = {
    "User-Agent": "PythonLearningProject/1.0"
}


def get_soup():
    response = requests.get(
        URL,
        headers=HEADERS,
        timeout=10
    )

    response.raise_for_status()

    return BeautifulSoup(
        response.text,
        "html.parser"
    )


# Challenge 1: Extract website title

def website_title(soup):
    print("Website Title:", soup.title.text)


# Challenge 2: Find all quote elements

def find_quotes(soup):
    quotes = soup.find_all("div", class_="quote")

    print("Total Quotes:", len(quotes))

    return quotes


# Challenge 3: Extract first quote

def first_quote(quotes):
    if quotes:
        print("First Quote:", quotes[0].find(
            "span", class_="text"
        ).text)


# Challenge 4: Extract author names

def get_authors(quotes):
    authors = [
        quote.find("small", class_="author").text
        for quote in quotes
    ]

    print("Authors:")

    for author in authors:
        print(author)


# Challenge 5: Extract all tags

def get_tags(quotes):
    all_tags = set()

    for quote in quotes:
        tags = quote.find_all("a", class_="tag")

        for tag in tags:
            all_tags.add(tag.text)

    print("Unique Tags:")

    for tag in sorted(all_tags):
        print(tag)


# Challenge 6: Count quotes

def count_quotes(quotes):
    print("Quote Count:", len(quotes))


# Challenge 7: Search quotes by author

def search_author(quotes):
    name = input("Enter author name: ").strip().lower()

    found = False

    for quote in quotes:

        author = quote.find(
            "small", class_="author"
        ).text

        if name in author.lower():

            print(quote.find(
                "span", class_="text"
            ).text)

            found = True

    if not found:
        print("No matching quotes found.")


# Challenge 8: Extract dictionaries

def extract_dictionaries(quotes):
    records = []

    for quote in quotes:

        text = quote.find(
            "span", class_="text"
        )

        author = quote.find(
            "small", class_="author"
        )

        if text and author:

            records.append({
                "Quote": text.text,
                "Author": author.text
            })

    print("Extracted Records:", len(records))

    return records


# Challenge 9: Save data to CSV

def save_csv(records):

    with open(
        "challenge_quotes.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["Quote", "Author"]
        )

        writer.writeheader()
        writer.writerows(records)

    print("CSV file saved successfully!")


# Challenge 10: Mini Quote Scraper

def main():

    try:
        soup = get_soup()

        quotes = find_quotes(soup)

        records = extract_dictionaries(quotes)

        while True:

            print("\nQUOTE SCRAPER")

            print("1. Website Title")
            print("2. First Quote")
            print("3. All Authors")
            print("4. All Tags")
            print("5. Count Quotes")
            print("6. Search Author")
            print("7. Save CSV")
            print("0. Exit")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                website_title(soup)

            elif choice == "2":
                first_quote(quotes)

            elif choice == "3":
                get_authors(quotes)

            elif choice == "4":
                get_tags(quotes)

            elif choice == "5":
                count_quotes(quotes)

            elif choice == "6":
                search_author(quotes)

            elif choice == "7":
                save_csv(records)

            elif choice == "0":
                print("Scraper closed.")
                break

            else:
                print("Invalid choice!")

    except requests.exceptions.RequestException as error:
        print("Request failed:", error)


if __name__ == "__main__":
    main()
