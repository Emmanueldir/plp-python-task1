import requests
import os
import validators
import uuid
from urllib.parse import urlparse

def main():
    # function to validate url 
    def validate_url(url):
        return bool(validators.url(url))
        
    # function to validate file ext.
    def v_extension(filename):
        ALLOWED_EXTENSION = {".webp", ".jpg", ".jpeg", ".png", ".pdf", ".jfif", ".avif"}
        _, ext = os.path.splitext(filename)
        return ext.lower() in ALLOWED_EXTENSION
    
    # function to get file extension
    def get_extension(content_type):
        content_type_map = {
            "webp" : ".webp",
            "jpeg" : ".jpg",
            "png" : ".png",
            "gif" : ".gif",
            "svg+xml" : ".svg",
            "pdf" : ".pdf",
            "jfif" : ".jfif"
        }
        
        try:
            subtype = content_type.split("/")[1].lower()
            return content_type_map.get(subtype)
        except IndexError:
            return ".jpg"
        
    # function to verify http header
    def check_content_type(content_type, content_types):
        for i in content_types:
            if content_type.startswith(i):
                return True
        return False

    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    urls = input("Please enter the image URL: ").split(", ")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        for url in urls:
            # handles blank input
            if not url.strip():
                print("Enter valid url")
                continue
            # validate url
            if validate_url(url):
            
                # fetch the image
                response = requests.get(url, timeout=10)
                response.raise_for_status()  # Raise exception for bad status codes
                
                content_type = response.headers.get("Content-Type", "").lower()
                content_types = ("image/jpeg", "image/png", "image/svg+xml", "image/webp", "image/gif")

                # check header type
                if check_content_type(content_type, content_types):
                    
                    # Extract filename from URL or generate one
                    parsed_url = urlparse(url)
                    filename = os.path.basename(parsed_url.path)
                    
                    # set default name if no filename
                    if not filename:
                        #filename = f"downloaded_image_{uuid.uuid4()}.jpg"
                        ext = get_extension(content_type)
                        filename = f"download_image_{uuid.uuid4()}{ext}"

                    # checks files for safety (extension) and saves image
                    if v_extension(filename):

                        # defines file path before saving
                        filepath = os.path.join("Fetched_Images", filename)
                            
                        # check if files exists, prevents downloading duplicate images
                        if not os.path.exists(filepath):     
                            with open(filepath, 'wb') as f:
                                f.write(response.content)
                                        
                                print(f"✓ Successfully fetched: {filename}")
                                print(f"✓ Image saved to {filepath}")
                                print("\nConnection strengthened. Community enriched.")
                        else:
                            print(f"{filename} already exists in path, skipping download")
                            continue
                    else:
                        print(f"Invalid file extension")
                else:
                    print(f"Unexpected content type: {content_type}")
                    continue 
              
        # error and exception handling
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
        if e.response.status_code == 404:
            print("Resource Not Found")
        elif e.response.status_code > 500:
            print(f"Server Error")
    except requests.exceptions.ConnectionError as e:
        print(f"Connection Error: Couldnt connect to sever")
    except requests.exceptions.Timeout as e:
        print(f"Timeout Error: The request timed out!")
    except ValueError as e:
        print(f"An Error occured: {e}")
    except OSError as e:
        print(f"An Error occured: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()