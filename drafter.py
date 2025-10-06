# drafter.py
import smtplib
from email.mime.text import MIMEText
from config import EMAIL_FROM, EMAIL_PASSWORD, PROPOSAL_TEMPLATE

def draft_proposal(lead):
    proposal = PROPOSAL_TEMPLATE.format(
        client_name="Client",  # Scrape if available
        job_title=lead['title'],
        keywords=' & '.join([kw for kw in ['MERN', 'React'] if kw in lead['title']]),  # Dynamic
        budget=lead['budget']
    )
    return proposal

def send_proposal(lead, proposal, to_email="client@example.com"):  # Get from scrape if possible
    msg = MIMEText(proposal)
    msg['Subject'] = f"Proposal for {lead['title']}"
    msg['From'] = EMAIL_FROM
    msg['To'] = to_email
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        server.send_message(msg)
    print(f"Proposal sent for {lead['title']}")

# Test: print(draft_proposal({'title': 'MERN Job', 'budget': '$600'}))