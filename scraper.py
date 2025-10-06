# upwork_scraper.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import requests  # Fallback for static pages

def setup_driver(headless=True):
    options = Options()
    if headless:
        options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver

def scrape_jobs(site_url, keywords):
    driver = setup_driver()
    jobs = []
    try:
        driver.get(site_url.format(keywords=' '.join(keywords)))  # e.g., f"https://example.com/jobs?search={keywords}"
        time.sleep(3)  # Wait for JS load
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        # Example selectors - ADAPT TO ACTUAL SITE (inspect elements)
        job_cards = soup.find_all('div', class_='job-card')  # Hypothetical class
        for card in job_cards:
            title = card.find('h2', class_='job-title').text.strip() if card.find('h2', class_='job-title') else 'N/A'
            budget = card.find('span', class_='budget').text.strip() if card.find('span', class_='budget') else 'N/A'
            location = card.find('span', class_='location').text.strip() if card.find('span', class_='location') else 'N/A'
            link = card.find('a')['href'] if card.find('a') else 'N/A'
            jobs.append({
                'title': title,
                'budget': budget,
                'location': location,
                'link': link,
                'keywords_match': any(kw.lower() in title.lower() for kw in keywords)
            })
        return jobs
    finally:
        driver.quit()

# Test: print(scrape_jobs("https://example-jobs.com/search?q={keywords}", ["MERN stack"]))