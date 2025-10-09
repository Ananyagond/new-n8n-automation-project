# main.py (Standalone: Scrape at 9 AM daily + email summary)
from scraper import scrape_jobs
from filter import qualify_leads
from drafter import draft_proposal, send_leads_summary  # Import both for proposals + email
from config import KEYWORDS
import schedule
import time
import sys

# Force UTF-8 for console output (fixes Windows encoding errors)
sys.stdout.reconfigure(encoding='utf-8')

def run_pipeline():
    print("Starting scrape...")
    try:
        jobs = scrape_jobs(KEYWORDS)
        print(f"Scraped {len(jobs)} jobs.")
        
        qualified = qualify_leads(jobs)
        print(f"Qualified {len(qualified)} leads.")
        
        if not qualified:
            print("No qualified leads.")
            return
        
        # Send email summary with all qualified leads (title, budget, location, link)
        send_leads_summary(qualified)
        
        # Optional: Print draft proposals locally (for console log)
        for lead in qualified:
            proposal = draft_proposal(lead)
            print(f"\n--- Proposal for '{lead['title'][:50]}...' ---")
            print(proposal)
            print("--- End Proposal ---\n")
        
        print("Pipeline complete.")
    except Exception as e:
        print(f"Error in pipeline: {e}")

# Schedule the pipeline to run daily at 9 AM
schedule.every().day.at("09:00").do(run_pipeline)

if __name__ == "__main__":
    print("Scheduler started. Waiting for 9 AM trigger (or run manually with run_pipeline() for test)...")
    while True:
        schedule.run_pending()  # Checks for due jobs
        time.sleep(60)  # Sleep 1 minute between checks