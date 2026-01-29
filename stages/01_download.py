import os
import requests

def download_file(url, output_path):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=headers, allow_redirects=True)
    response.raise_for_status()
    with open(output_path, 'wb') as f:
        f.write(response.content)

if __name__ == "__main__":
    url = "https://www.fda.gov/media/160597/download?attachment"
    output_dir = "download"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "DILIst_Supplementary_Table.xlsx")
    print(f"Downloading {url} to {output_path}")
    download_file(url, output_path)
