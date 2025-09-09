import requests
import os
import mimetypes
import hashlib
from urllib.parse import urlparse

def sanitize_filename(filename):
    # Filename is safe 
    return "".join(c if c.isalnum() or c in ['.', '_', '-'] else '_' for c in filename)

def calculate_hash(content):
   # Generate SHA256 hash for file content.
    return hashlib.sha256(content).hexdigest()

def fetch_image(url, seen_hashes, max_size=10*1024*1024):  # 10 MB max
    try:
        # Fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        headers = response.headers

        # --- Header 1: Content-Type ---
        content_type = headers.get("Content-Type", "")
        if not content_type.startswith("image"):
            print(f"✗ Skipped (not an image): {url}\n")
            return

        # --- Header 2: Content-Length ---
        content_length = headers.get("Content-Length")
        if content_length and int(content_length) > max_size:
            print(f"✗ Skipped (file too large): {url}\n")
            return

        # --- Header 3: ETag duplicate detection ---
        etag = headers.get("ETag")
        if etag and etag in seen_hashes:
            print(f"✗ Skipped (duplicate by ETag): {url}\n")
            return

        # --- Duplicate Check by Hash ---
        file_hash = calculate_hash(response.content)
        if file_hash in seen_hashes:
            print(f"✗ Skipped (duplicate by content hash): {url}\n")
            return
        seen_hashes.add(file_hash)
        if etag:
            seen_hashes.add(etag)

        # --- Header 4: Content-Disposition (suggested filename) ---
        filename = None
        if "Content-Disposition" in headers:
            parts = headers["Content-Disposition"].split("filename=")
            if len(parts) > 1:
                filename = parts[1].strip('"')

        # Extract filename safely from URL if not provided
        if not filename:
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                ext = mimetypes.guess_extension(content_type.split(";")[0]) or ".jpg"
                filename = "downloaded_image" + ext

        filename = sanitize_filename(filename)
        filepath = os.path.join("Fetched_Images", filename)

        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"  Content-Type: {content_type}")
        print(f"  Content-Length: {content_length or 'unknown'}")
        if etag:
            print(f"  ETag: {etag}")
        if headers.get("Last-Modified"):
            print(f"  Last-Modified: {headers['Last-Modified']}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error with {url}: {e}\n")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}\n")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    os.makedirs("Fetched_Images", exist_ok=True)

    # Get multiple URLs from user
    urls = input("Please enter image URLs (comma-separated): ").split(",")

    # Store hashes and ETags of downloaded images
    seen_hashes = set()

    # Fetch each image
    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url, seen_hashes)

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
