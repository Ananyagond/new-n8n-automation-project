# scraper.py (Full Updated: HTML stripping + junk-filtered budget extraction)
import requests
import xml.etree.ElementTree as ET
import re
from config import KEYWORDS
from bs4 import BeautifulSoup

def scrape_jobs(keywords):
    url = "https://weworkremotely.com/categories/remote-programming-jobs.rss"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    jobs = []
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        print(f"Debug: Status {response.status_code} for WWR RSS")
        
        root = ET.fromstring(response.content)
        
        for item in root.findall('.//item')[:20]:
            title = item.find('title').text.strip() if item.find('title') is not None else 'N/A'
            description_html = item.find('description').text or ''
            # Strip HTML tags to clean text
            soup = BeautifulSoup(description_html, 'html.parser')
            description = soup.get_text().strip()
            link = item.find('link').text.strip() if item.find('link') is not None else 'N/A'
            
            full_text = (title + ' ' + description).lower()
            
            # Keyword matching: For each phrase, check if ALL words are in full_text
            keywords_match = False
            for phrase in keywords:
                if all(word.lower() in full_text for word in phrase):
                    keywords_match = True
                    break
            
            if not keywords_match:
                continue
            
            budget = extract_budget(description)
            location = extract_location(description) or 'Remote'
            
            jobs.append({
                'title': title,
                'budget': budget,
                'location': location,
                'link': link,
                'description': description,
                'keywords_match': True
            })
        print(f"Debug: {len(jobs)} keyword-matching jobs from WWR (e.g., '{jobs[0]['title'][:50]}...' if any).")
        return jobs
    except Exception as e:
        print(f"Scrape error: {e}")
        return []

def extract_budget(text):
    # Search for salary contexts first (e.g., after "salary range:", "$95,000–$115,000")
    text_lower = text.lower()
    if any(phrase in text_lower for phrase in ['salary range', 'compensation', 'usd per year', 'annual salary']):
        # Find ranges or singles: $95,000–$115,000 or $75,000 to $85,000
        matches = re.findall(r'\$?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)(?:\s*[-–to]+\s*\$?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?))?', text)
        if matches:
            mins = []
            for m in matches:
                for val in m:
                    if val:
                        clean_val = int(re.sub(r'[^\d]', '', val))
                        if clean_val > 10000:  # Filter junk (e.g., skip "100%" → 100)
                            mins.append(clean_val)
            if mins:
                return f"${min(mins):,}"  # Min of range, formatted
        # Fallback to any large $number in context
        fallback = re.search(r'\$?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)', text)
        if fallback:
            clean_val = int(re.sub(r'[^\d]', '', fallback.group(1)))
            if clean_val > 10000:
                return f"${fallback.group(1)}"
    return 'N/A'

def extract_location(text):
    text_lower = text.lower()
    if 'united states' in text_lower:
        return 'US'
    if 'brazil' in text_lower:
        return 'Brazil'  # Or filter out if not preferred
    match = re.search(r'(us|usa|remote|eu|worldwide|new york|california|london|canada|italy)', text, re.IGNORECASE)
    return match.group(1) if match else 'Remote'

# print(scrape_jobs(KEYWORDS))