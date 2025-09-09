# 🖼️ Ubuntu Image Fetcher

A Python tool for **mindfully collecting images from the web** with built-in security and duplicate prevention features.

---

## ✨ Features
- ✅ Downloads images from user-provided URLs  
- ✅ Checks important HTTP headers before saving:
  - **Content-Type** → ensures the file is an image  
  - **Content-Length** → prevents downloading very large files (default: 10MB)  
  - **ETag** → detects duplicates across servers  
  - **Content-Disposition** → uses server-suggested filenames when available  
  - **Last-Modified** → displays when the file was last updated  
- ✅ Prevents duplicate downloads using **ETag** and **SHA256 hash comparison**  
- ✅ Sanitizes filenames to avoid unsafe characters  
- ✅ Saves all files in a `Fetched_Images` folder  

---

## 🚀 Usage


### 1. Clone the repository (or copy the script)
```bash
git clone https://github.com/1-annrita/Ubuntu_Requests.git
cd python-wk6-assignment
```

### 2. Install dependencies
```bash
pip install requests
```

### 3. Run the script
```bash
python image_fetcher.py
```

### 4. Enter image URLs (comma-separated)
Example: 

Please enter image URLs (comma-separated): https://images.pexels.com/photos/33708394/pexels-photo-33708394.jpeg, https://images.pexels.com/photos/33486869/pexels-photo-33486869.jpeg


### 5. Find your downloaded images in:

Fetched_Images/


### 6. 📂 Example Output
✓ Successfully fetched: pexels-photo-33708394.jpeg
  Content-Type: image/jpeg
  Content-Length: 1518868
  Last-Modified: Mon, 01 Sep 2025 09:33:06 GMT
✓ Image saved to Fetched_Images\pexels-photo-33708394.jpeg

✓ Successfully fetched: pexels-photo-33486869.jpeg
  Content-Type: image/jpeg
  Content-Length: 3704683
  Last-Modified: Mon, 08 Sep 2025 16:52:30 GMT
✓ Image saved to Fetched_Images\pexels-photo-33486869.jpeg

Connection strengthened. Community enriched.



