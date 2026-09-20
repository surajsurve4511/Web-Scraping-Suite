import os
import socket
import ssl
import whois
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from pprint import pprint

# Function to download files (images and attachments)
def download_file(url, folder_name):
    try:
        local_filename = os.path.join(folder_name, url.split("/")[-1])  # Save the file with its original name
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"Downloaded: {local_filename}")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

# Function to get SSL certificate information
def get_ssl_certificate(hostname):
    context = ssl.create_default_context()
    with socket.create_connection((hostname, 443)) as sock:
        with context.wrap_socket(sock, server_hostname=hostname) as ssock:
            certificate = ssock.getpeercert()
            return certificate

# Function to fetch HTTP headers
def get_http_headers(url):
    response = requests.head(url)
    return response.headers

# Function to fetch DNS information
def get_dns_info(domain):
    ip_address = socket.gethostbyname(domain)
    return ip_address

# Function to fetch Whois data
def get_whois_info(domain):
    domain_info = whois.whois(domain)
    return domain_info

# Function to scrape the webpage
def scrape_page(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')

    # ----- Extracting Text Data -----
    print("\n--- All Text Data ---")
    text_data = soup.get_text(strip=True)
    print(text_data)

    # ----- Extracting Headings -----
    print("\n--- All Headings (h1, h2, h3, h4, h5, h6) ---")
    headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
    for heading in headings:
        print(heading.get_text(strip=True))

    # ----- Extracting Links -----
    print("\n--- All Links (URLs) ---")
    links = soup.find_all('a')
    for link in links:
        href = link.get('href')
        if href:
            print(f"Link: {urljoin(url, href)}")

    # ----- Extracting Images -----
    print("\n--- All Images ---")
    images = soup.find_all('img')
    for image in images:
        src = image.get('src')
        alt = image.get('alt')
        if src:
            img_url = urljoin(url, src)
            print(f"Image Source: {img_url}")
            if alt:
                print(f"Image Alt Text: {alt}")

    # ----- Extracting Attachments -----
    print("\n--- All Attachments (Downloadable Files) ---")
    attachments = soup.find_all('a', href=True)
    for attachment in attachments:
        href = attachment.get('href')
        if any(href.endswith(ext) for ext in ['.pdf', '.docx', '.zip', '.rar', '.pptx', '.xlsx']):
            file_url = urljoin(url, href)
            print(f"Attachment Link: {file_url}")
            # Uncomment to download attachments
            # download_file(file_url, 'attachments')

    # ----- Extracting Paragraphs -----
    print("\n--- All Paragraphs ---")
    paragraphs = soup.find_all('p')
    for paragraph in paragraphs:
        print(paragraph.get_text(strip=True))

    # ----- Extracting Meta Information -----
    print("\n--- Meta Information ---")
    title = soup.title.get_text() if soup.title else "No Title"
    print(f"Title: {title}")

    description = soup.find('meta', attrs={'name': 'description'})
    if description:
        print(f"Description: {description.get('content')}")
    else:
        print("No meta description available.")

# Main function
def main():
    url = 'https://aaplesarkar.mahaonline.gov.in/en'  # Replace with the URL you want to scrape
    domain = url.split("//")[-1].split("/")[0]  # Extract domain from URL

    print(f"Scraping website: {url}\n")
    
    # Scrape webpage data
    scrape_page(url)

    # Extract server-side information
    print("\n--- Server-Side Information ---")
    # HTTP headers
    headers = get_http_headers(url)
    print("\n--- HTTP Headers ---")
    for header, value in headers.items():
        print(f"{header}: {value}")
    
    # DNS Information
    ip_address = get_dns_info(domain)
    print(f"\nDNS Information (IP Address) for {domain}: {ip_address}")
    
    # SSL Certificate Information
    certificate = get_ssl_certificate(domain)
    print("\n--- SSL/TLS Certificate Information ---")
    pprint(certificate)
    
    # Whois Information
    whois_info = get_whois_info(domain)
    print("\n--- Whois Information ---")
    print(whois_info)

# Create directories to save files
if not os.path.exists('images'):
    os.makedirs('images')

if not os.path.exists('attachments'):
    os.makedirs('attachments')

if __name__ == "__main__":
    main()
