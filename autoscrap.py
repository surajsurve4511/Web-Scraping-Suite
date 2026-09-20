import requests
from bs4 import BeautifulSoup
import schedule
import time
import logging
import datetime
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Configure logging
logging.basicConfig(filename='error.log', level=logging.ERROR, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Keywords list for each specific website
keywords_dict = {
    "https://gate2025.iitr.ac.in/index.html": ["Notices", "Updates", "Exam"],
    "https://hack2skill.com/": [ "Explore Hackathons","Hackathons", "Events"],
    "https://www.sih.gov.in/": ["Announcements", "Notices", "Updates"],
    "https://jobs.careers.microsoft.com/global/en/job/1764955/Technology-Consulting%3A-Summer-internship": ["New Job", "Internship", "Technology Consulting"]
}

# Configure Selenium WebDriver
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in headless mode
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

def fetch_dynamic_content(url):
    """Fetches the content of a website using Selenium."""
    try:
        driver.get(url)
        time.sleep(5)  # Wait for content to load
        page_source = driver.page_source
        return BeautifulSoup(page_source, 'html.parser')
    except Exception as e:
        logging.error(f"Error fetching dynamic content for {url}: {e}")
        return None

def extract_section_content(soup, keyword):
    """Finds content under a keyword section in the HTML."""
    content = ""
    headers = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'], string=lambda text: text and keyword.lower() in text.lower())
    for header in headers:
        sibling = header.find_next_sibling()
        while sibling:
            if sibling.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                break
            if sibling.name in ['p', 'ul', 'div', 'ol']:
                content += sibling.get_text(separator=' ', strip=True) + "\n"
            sibling = sibling.find_next_sibling()
    return content.strip()

def check_websites():
    for url, keywords in keywords_dict.items():
        try:
            soup = fetch_dynamic_content(url)  # Use Selenium to fetch content
            if not soup:
                continue

            for keyword in keywords:
                section_content = extract_section_content(soup, keyword)
                if section_content:
                    extracted_info = f"Content under '{keyword}':\n{section_content}"
                else:
                    extracted_info = f"No content found under '{keyword}'."

                with open("log.txt", "a") as f:
                    f.write(f"{datetime.datetime.now()}: {url}\n")
                    f.write(f"  - {extracted_info}\n\n")
                print(f"Checked {url} for '{keyword}':\n{extracted_info}\n")

        except Exception as e:
            logging.error(f"Error processing {url}: {e}")

# Schedule the script to run every hour
# schedule.every(1).hours.do(check_websites)

if __name__ == "__main__":
    print("Starting the website checking scheduler with Selenium...")
    check_websites()
    # while True:
    #     schedule.run_pending()
    #     time.sleep(60)
