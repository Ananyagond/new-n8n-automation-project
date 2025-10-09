# config.py (Updated keywords for better matching)
KEYWORDS = [
    ["MERN", "stack"],  # Matches if both words present
    ["React", "Native", "app"],  # Matches if all three present
    ["Custom", "SaaS"]  # Matches if both present
]
MIN_BUDGET = 50000  # $50k min (WWR is yearly; adjust to 500 for hourly if needed)
PREFERRED_LOCATIONS = ["US", "Remote", "EU", "Worldwide", "Canada"]  # Add for more hits
EMAIL_FROM = "ananyagond2004@gmail.com"
EMAIL_PASSWORD = "hupo jbuf asdx atbl"  # Change to real app password!
PROPOSAL_TEMPLATE = """
Hi {client_name},

I'm excited about your {job_title} project! With 5+ years in {keywords}, I can deliver a robust solution.

Budget fit: {budget}
Timeline: 2-4 weeks

Let's chat!
Best, Your Name
"""