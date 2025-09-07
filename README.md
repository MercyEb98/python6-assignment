🌍 Ubuntu-Inspired Image Fetcher

"I am because we are" — Ubuntu Philosophy

This project is a Python tool inspired by the spirit of Ubuntu:

Community: connecting to the web to fetch shared resources

Respect: handling errors gracefully

Sharing: saving and organizing images for later use

Practicality: providing a real-world solution for mindful downloading

📌 Features

✅ Fetch one or multiple images in a single run

✅ Automatically creates a Fetched_Images directory (if it doesn’t exist)

✅ Extracts filenames from URLs (or generates one if missing)

✅ Validates HTTP headers (Content-Type) to ensure only images are saved

✅ Prevents duplicate downloads (skips files that already exist)

✅ Handles network errors, invalid URLs, and timeouts gracefully

✅ Displays clear terminal output with success (✓) and error (✗) indicators

🛠️ Technologies Used

Python 3.x

Requests → for fetching images from the web

os → for file management

urllib.parse → for extracting filenames from URLs

🚀 How to Run

Clone the repository

git clone https://github.com/your-username/Ubuntu_Requests.git
cd Ubuntu_Requests


Install dependencies

pip install requests


Run the script

python ubuntu_image_fetcher.py


Enter one or more image URLs (separated by spaces):

Please enter one or more image URLs (separated by spaces): https://example.com/img1.jpg https://example.com/img2.png

✅ Example Terminal Output
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter one or more image URLs (separated by spaces): \
https://example.com/ubuntu-wallpaper.jpg https://example.com/not-an-image.txt

✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg

✗ Skipping: https://example.com/not-an-image.txt (not an image, Content-Type=text/plain)

Connection strengthened. Community enriched.

📂 Project Structure
Ubuntu_Requests/
│── ubuntu_image_fetcher.py   # Main script
│── Fetched_Images/           # Saved images (created automatically)
│── README.md                 # Documentation
│── screenshot.png            # (Optional) add a real screenshot for GitHub

🖥️ Demo (Optional Screenshot)

You can add a real screenshot to your repo and link it in the README:

![Ubuntu Image Fetcher Demo](screenshot.png)

🌍 Ubuntu Principles in Action

Community: Connects to shared resources across the web

Respect: Error handling ensures graceful interaction

Sharing: Organizes downloaded images for later appreciation

Practicality: A simple, useful tool for real-world tasks

🤝 Contribution

Contributions are welcome! Feel free to fork this repo and enhance the script (e.g., support for parallel downloads, GUI interface, or advanced logging).
