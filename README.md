# 🌍 Ubuntu Image Fetcher

A mindful Python tool for downloading and organizing images from the web, built with the spirit of **Ubuntu philosophy**:  
> *“A person is a person through other persons.”*  

This program demonstrates how **community, respect, sharing, and practicality** can be woven into software development.  

---

## ✨ Features

- 📦 Fetch images from the web using the **requests** library  
- 🛡️ Graceful error handling for connection issues and invalid URLs  
- 🗂️ Automatic folder creation (`Fetched_Images/`)  
- 🔎 Extracts filenames from URLs or generates unique ones based on content type  
- 🚫 Prevents downloading duplicate images using content hashing  
- ⚠ Warns before downloading large files (>10MB)  
- 🌐 Supports multiple URLs at once (comma-separated input)  
- 🌟 Mimics a browser request using custom HTTP headers  

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/ziyin-worku/Ubuntu_Requests-week-6-python-assignement.git
cd Ubuntu_Requests-week-6-python-assignement
2. Install requirements
Make sure you have Python 3 installed, then install dependencies:

bash
Copy code
pip install requests
3. Run the program
bash
Copy code
python ubuntu_fetcher.py
📖 Example Run
pgsql
Copy code
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URLs (separated by commas): https://example.com/ubuntu1.jpg, https://example.com/ubuntu2.jpg

Processing: https://example.com/ubuntu1.jpg
✓ Successfully fetched: ubuntu1.jpg
✓ Image saved to Fetched_Images/ubuntu1.jpg
✓ Content-Type: image/jpeg, Size: 102345 bytes

Processing: https://example.com/ubuntu2.jpg
⚠ Warning: This is a large file (>10MB)
Do you want to continue? (y/N): y
✓ Successfully fetched: ubuntu2.jpg
✓ Image saved to Fetched_Images/ubuntu2.jpg
✓ Content-Type: image/jpeg, Size: 12567890 bytes

Connection strengthened. Community enriched.