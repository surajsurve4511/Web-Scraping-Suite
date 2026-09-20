import requests
from bs4 import BeautifulSoup
import schedule
import time
import logging
import datetime

# Configure logging
logging.basicConfig(filename='error.log', level=logging.ERROR,
                    format='%(asctime)s - %(levelname)s - %(message)s')

# Keywords list for each specific website
keywords_dict = {
    "https://gate2025.iitr.ac.in/index.html": ["Notices", "Updates", "Exam"],
    "https://hack2skill.com/": ["Explore Hackathons","Events", "Hackathon", "Challenges"],
    "https://www.sih.gov.in/": ["Announcements", "Notices", "Updates"],
    "https://jobs.careers.microsoft.com/global/en/job/1764955/Technology-Consulting%3A-Summer-internship": ["New Job", "Internship", "Technology Consulting"]
}

def extract_section_content(soup, keyword):
    """Finds content under a keyword section in the HTML."""
    content = ""
    
    # Look for headers containing the keyword
    headers = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'], string=lambda text: text and keyword.lower() in text.lower())
    
    for header in headers:
        # Look for next sibling elements (e.g., <p>, <ul>, <div>) under the header
        sibling = header.find_next_sibling()
        while sibling:
            # Stop if we encounter another header, which likely indicates a new section
            if sibling.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                break
            # Append text from lists, paragraphs, or divs
            if sibling.name in ['p', 'ul', 'div', 'ol']:
                content += sibling.get_text(separator=' ', strip=True) + "\n"
            sibling = sibling.find_next_sibling()
    
    return content.strip()

def check_websites():
    for url, keywords in keywords_dict.items():
        try:
            # Fetch the webpage content
            response = requests.get(url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            for keyword in keywords:
                section_content = extract_section_content(soup, keyword)

                # Prepare extracted information for logging
                if section_content:
                    extracted_info = f"Content under '{keyword}':\n{section_content}"
                else:
                    extracted_info = f"No content found under '{keyword}'."

                # Log the extracted information to a file
                with open("log.txt", "a") as f:
                    f.write(f"{datetime.datetime.now()}: {url}\n")
                    f.write(f"  - {extracted_info}\n\n")

                print(f"Checked {url} for '{keyword}':\n{extracted_info}\n")

        except requests.exceptions.RequestException as e:
            logging.error(f"Error fetching {url}: {e}")
        except Exception as e:
            logging.error(f"Error processing {url}: {e}")

# Schedule the script to run every hour
# schedule.every(1).hours.do(check_websites)

if __name__ == "__main__":
    print("Starting the website checking scheduler...")
    check_websites()

    # Run the scheduler
    # while True:
    #     schedule.run_pending()
    #     time.sleep(60)
