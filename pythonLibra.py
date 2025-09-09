import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    print("Ubuntu-Inspired Image Fetcher")
    print('"I am because we are." Let’s respectfully fetch and share images!\n')
    
    url = input("Please enter the image URL: ").strip()
    
    # Create directory for images
    image_dir = Path("Fetched_Images")
    image_dir.mkdir(exist_ok=True)
    
    try:
        # Send HTTP request
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise error for HTTP errors
        
        # Try extracting filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename, generate one
        if not filename:
            filename = "downloaded_image.jpg"
        else:
            # Ensure filename has an extension
            if not os.path.splitext(filename)[1]:
                filename += ".jpg"
        
        # Full path to save image
        save_path = image_dir / filename
        
        # Save image in binary mode
        with open(save_path, "wb") as file:
            file.write(response.content)
        
        print(f"Success! Image saved as: {save_path}")
    
    except requests.exceptions.MissingSchema:
        print("Error: The URL is not valid. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect. Please check your internet or the URL.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP Error: {http_err}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()