import requests
import sys

def download_file(url, filename):
    """
    Downloads a file from a URL and shows a progress bar.
    """
    try:
        # Use a 'with' statement to ensure resources are managed properly
        with requests.get(url, stream=True) as r:
            # Check if the request was successful
            r.raise_for_status()
            
            # Open the local file for writing in binary mode
            with open(filename, 'wb') as f:
                # Get the total file size from the response headers
                total_length = r.headers.get('content-length')
                
                if total_length is None: # No content-length header
                    f.write(r.content)
                else:
                    downloaded = 0
                    total_length = int(total_length)
                    # Download the file in chunks of 8KB
                    for chunk in r.iter_content(chunk_size=8192):
                        downloaded += len(chunk)
                        f.write(chunk)
                        
                        # Calculate and display the progress
                        done = int(50 * downloaded / total_length)
                        # \r moves the cursor to the beginning of the line
                        sys.stdout.write(f"\r[{'=' * done}{' ' * (50-done)}] {downloaded/1048576:.2f}MB / {total_length/1048576:.2f}MB")
                        sys.stdout.flush()
        
        print(f"\n\n✅ Download complete! File saved as '{filename}'")

    except requests.exceptions.RequestException as e:
        print(f"\n❌ An error occurred during download: {e}")
    except IOError as e:
        print(f"\n❌ File error: Could not write to '{filename}'. {e}")

if __name__ == "__main__":
    # Get user input
    file_url = input("Enter the direct URL of the file: ")
    save_as = input("Enter the filename to save it as (e.g., my_file.zip): ")

    if file_url and save_as:
        print(f"Downloading from {file_url}...")
        download_file(file_url, save_as)
    else:
        print("❗️ URL and filename are required.")