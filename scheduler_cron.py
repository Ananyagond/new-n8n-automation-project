# scheduler_cron.py (Cron-like scheduling)
from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

def your_task():  # Replace with your scrape/email function
    print("Running scheduled task at 9 AM!")
    # Your code: scrape_jobs(), qualify_leads(), send_email(), etc.
    # e.g., run_pipeline() from your main.py

# Create scheduler
sched = BlockingScheduler()

# Cron trigger: minute hour day month day_of_week (like crontab)
# "0 9 * * *" = 9 AM daily (minute 0, hour 9, every day/month/weekday)
sched.add_job(your_task, CronTrigger.from_crontab('0 9 * * *'))

print("Scheduler started. Waiting for 9 AM...")
sched.start()  # Blocks and runs forever