import requests
import os
import hashlib
from urllib.parse import urlparse
import mimetypes

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URLs from user (supporting multiple URLs separated by commas)
    urls_input = input("Please enter the image URLs (separated by commas): ")
    urls = [url.strip() for url in urls_input.split(',') if url.strip()]
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    # Set to track downloaded image hashes to prevent duplicates
    downloaded_hashes = set()
    
    for url in urls:
        try:
            print(f"\nProcessing: {url}")
            
            # Fetch the image with headers to mimic a browser
            headers = {
                'User-Agent': 'Ubuntu_Requests-week-6-python-assignement/1.0 (Community Image Collector)'
            }
            
            response = requests.get(url, headers=headers, timeout=10, stream=True)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Check important HTTP headers before proceeding
            content_type = response.headers.get('content-type', '')
            content_length = response.headers.get('content-length')
            
            # Validate that the content is an image
            if not content_type.startswith('image/'):
                print(f"✗ Skipping {url}: Not an image (Content-Type: {content_type})")
                continue
                
            # Warn about large files
            if content_length and int(content_length) > 10 * 1024 * 1024:  # 10 MB
                print("⚠ Warning: This is a large file (>10MB)")
                proceed = input("Do you want to continue? (y/N): ")
                if proceed.lower() != 'y':
                    print("Skipping large file.")
                    continue
            
            # Extract filename from URL or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            
            if not filename:
                # Generate filename based on content type
                extension = mimetypes.guess_extension(content_type) or '.bin'
                filename = f"downloaded_image{extension}"
            
            # Calculate hash of the image content to check for duplicates
            content_hash = hashlib.md5(response.content).hexdigest()
            
            if content_hash in downloaded_hashes:
                print(f"✗ Skipping {url}: Duplicate image detected")
                continue
                
            # Save the image
            filepath = os.path.join("Fetched_Images", filename)
            
            # Handle filename conflicts
            counter = 1
            base, ext = os.path.splitext(filepath)
            while os.path.exists(filepath):
                filepath = f"{base}_{counter}{ext}"
                counter += 1
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            downloaded_hashes.add(content_hash)
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            print(f"✓ Content-Type: {content_type}, Size: {len(response.content)} bytes")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()