"""
Ubuntu-Inspired Image Fetcher 🐧
--------------------------------
"I am because we are" – Ubuntu Philosophy

This program connects to the wider web community, respectfully fetches
shared images, and organizes them into a local directory for later appreciation.

Features:
- Fetches one or multiple images from user-provided URLs
- Creates 'Fetched_Images' directory if it doesn't exist
- Extracts or generates filenames
- Checks HTTP headers to ensure response is an image
- Skips duplicates if file already exists
- Handles errors gracefully without crashing
"""

import os
import requests
from urllib.parse import urlparse

SAVE_DIR = "Fetched_Images"

def fetch_image(url: str) -> None:
    """Download and save an image from a given URL, handling errors gracefully."""
    try:
        # Create directory if it doesn’t exist
        os.makedirs(SAVE_DIR, exist_ok=True)

        # Request the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Check Content-Type header to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipping: {url} (not an image, Content-Type={content_type})")
            return

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join(SAVE_DIR, filename)

        # Prevent duplicate downloads
        if os.path.exists(filepath):
            print(f"✗ Skipping duplicate: {filename} already exists.")
            return

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.MissingSchema:
        print(f"✗ Invalid URL: {url} (include http:// or https://)")
    except requests.exceptions.Timeout:
        print(f"✗ Connection timed out for {url}")
    except requests.exceptions.HTTPError as http_err:
        print(f"✗ HTTP error for {url}: {http_err}")
    except requests.exceptions.RequestException as err:
        print(f"✗ Network error for {url}: {err}")
    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user (separated by spaces)
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    if not urls:
        print("✗ No URLs provided. Exiting.")
        return

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
