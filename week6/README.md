# Ubuntu-Inspired Image Fetcher  

> *The Wisdom of Ubuntu: "I am because we are."*  

In the spirit of Ubuntu—which emphasizes community, sharing, and respect, this project is a mindful tool for interacting with the global community of the internet. It fetches and organizes shared images in a safe, structured, and considerate way.  

---

## About  

The **Ubuntu-Inspired Image Fetcher** is a Python script that allows users to download images from one or more URLs while applying safety checks and thoughtful design choices. It is more than just a downloader: it reflects principles of care and responsibility when working with shared online resources.  

---

## Description  

The script:  
- Prompts the user for one or multiple image URLs.  
- Uses the `requests` library to fetch images.  
- Creates a directory called **Fetched_Images** if it doesn’t exist.  
- Extracts the filename from the URL, or generates one if missing.  
- Validates file extensions and falls back to HTTP headers when needed.  
- Handles errors gracefully—because not all connections succeed.  

---

## Key Features  

1. **Multiple URLs Support** – enter several URLs at once.  
2. **Security Precautions** – validates extensions and checks `Content-Type`.  
3. **Duplicate Prevention** – skips already existing files.  
4. **HTTP Header Validation** – ensures downloaded content is a real image.  
5. **Robust Error Handling** – manages timeouts, bad URLs, and failed requests.  


