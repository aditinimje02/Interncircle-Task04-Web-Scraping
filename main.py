
import requests
import json
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

def extract_data():

    try:
        print("Connecting to website...")

        response = requests.get(
            url,
            timeout=(10, 60),
            headers={"User-Agent": "Mozilla/5.0"}
        )

        if response.status_code == 200:

            print("Website connected successfully!")
            print("Status Code:", response.status_code)

            soup = BeautifulSoup(response.text, "html.parser")

            extracted_data = []

            # Extract quotes and authors
            quotes = soup.find_all("div", class_="quote")

            for quote in quotes:

                text = quote.find("span", class_="text")
                author = quote.find("small", class_="author")

                tags = quote.find_all("a", class_="tag")

                data = {
                    "quote": text.get_text(strip=True) if text else "",
                    "author": author.get_text(strip=True) if author else "",
                    "tags": [tag.get_text(strip=True) for tag in tags]
                }

                extracted_data.append(data)

            # Save data in JSON
            with open("extracted_data.json", "w", encoding="utf-8") as file:
                json.dump(extracted_data, file, indent=4, ensure_ascii=False)

            # Save data in clean text
            with open("extracted_data.txt", "w", encoding="utf-8") as file:

                for item in extracted_data:
                    file.write("Quote: " + item["quote"] + "\n")
                    file.write("Author: " + item["author"] + "\n")
                    file.write("Tags: " + ", ".join(item["tags"]) + "\n")
                    file.write("-" * 50 + "\n")

            print("\nTotal quotes extracted:", len(extracted_data))
            print("JSON file saved successfully!")
            print("Text file saved successfully!")

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    except Exception as error:
        print("Error:", error)


def main():
    print("===== WEB DATA EXTRACTOR =====")
    extract_data()


if __name__ == "__main__":
    main()
