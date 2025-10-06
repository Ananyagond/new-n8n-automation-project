# main.py
from scraper import scrape_jobs
from filter import qualify_leads
from drafter import draft_proposal, send_proposal
from config import KEYWORDS
import time

def run_pipeline(site_url):
    print("Starting scrape...")
    try:
        jobs = scrape_jobs(site_url, KEYWORDS)
        print(f"Scraped {len(jobs)} jobs.")
        
        qualified = qualify_leads(jobs)
        print(f"Qualified {len(qualified)} leads.")
        
        if not qualified:
            print("No qualified leads found.")
            return
        
        for lead in qualified:
            proposal = draft_proposal(lead)
            print(f"--- Proposal for {lead.get('title', 'Unknown Job')} ---")
            print(proposal)
            print("--- End Proposal ---")
            # send_proposal(lead, proposal)  # Uncomment only after testing
    except Exception as e:
        print(f"Error in pipeline: {e}")
    finally:
        print("Pipeline complete.")

if __name__ == "__main__":
    SITE_URL = "https://www.upwork.com/nx/search/jobs/?q=react%20developer"  # Replace with a real compliant URL for testing
    run_pipeline(SITE_URL)