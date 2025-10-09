# drafter.py (Fixed: Proper keywords joining for list-of-lists)
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import EMAIL_FROM, EMAIL_PASSWORD, PROPOSAL_TEMPLATE, KEYWORDS  # Import KEYWORDS


def send_leads_summary(qualified_leads, to_email="ananyagond2004@gmail.com"):
    if not qualified_leads:
        return  # No email if no leads
    
    # Format body as simple text list
    body = "Qualified Leads Summary:\n\n"
    for lead in qualified_leads:
        body += f"Title: {lead.get('title', 'N/A')}\n"
        body += f"Budget: {lead.get('budget', 'N/A')}\n"
        body += f"Location: {lead.get('location', 'N/A')}\n"
        body += f"Link: {lead.get('link', 'N/A')}\n\n"
    
    msg = MIMEMultipart()
    msg['Subject'] = f"{len(qualified_leads)} New Qualified Leads from Scraper"
    msg['From'] = EMAIL_FROM
    msg['To'] = to_email
    msg.attach(MIMEText(body, 'plain'))  # Plain text for simplicity
    
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(EMAIL_FROM, EMAIL_PASSWORD)
            server.send_message(msg)
        print(f"Summary email sent with {len(qualified_leads)} leads.")
    except Exception as e:
        print(f"Email send error: {e}")

def draft_proposal(lead):
    # Join phrases from KEYWORDS list-of-lists
    keywords_str = ', '.join([' '.join(phrase) for phrase in KEYWORDS])
    proposal = PROPOSAL_TEMPLATE.format(
        client_name="Client",  # Scrape if available
        job_title=lead.get('title', 'project'),
        keywords=keywords_str,  # Now "MERN stack, React Native app, Custom SaaS"
        budget=lead.get('budget', 'TBD')
    )
    return proposal

def send_proposal(lead, proposal, to_email="ananyagond2004@gmail.com"):
    msg = MIMEText(proposal)
    msg['Subject'] = f"Proposal for {lead.get('title', 'project')}"
    msg['From'] = EMAIL_FROM
    msg['To'] = to_email
    
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL_FROM, EMAIL_PASSWORD)
        server.send_message(msg)
    print(f"Proposal sent for {lead.get('title', 'project')}")

# Test: print(draft_proposal({'title': 'MERN Job', 'budget': '$95,000'}))