# filter.py (Fixed: Print after all columns; robust parsing)
import pandas as pd
import re
from config import MIN_BUDGET, PREFERRED_LOCATIONS

def qualify_leads(jobs):
    df = pd.DataFrame(jobs)
    if df.empty:
        print("Debug: No jobs to filter.")
        return []
    
    def parse_budget(budget_str):
        if budget_str == 'N/A':
            return 0
        # Clean: Remove $, commas, spaces; convert to int
        cleaned = re.sub(r'[^\d]', '', budget_str)
        return int(cleaned) if cleaned.isdigit() else 0
    
    df['budget_num'] = df['budget'].apply(parse_budget)
    df['location_match'] = df['location'].apply(lambda loc: any(re.search(pref, str(loc), re.I) for pref in PREFERRED_LOCATIONS))
    
    # Debug print AFTER both columns are added
    print(df[['title', 'budget', 'budget_num', 'location', 'location_match']])
    
    qualified = df[
        (df['budget_num'] >= MIN_BUDGET) &
        (df['location_match']) &
        (df['keywords_match'])
    ].to_dict('records')
    
    # Optional fallback: Qualify no-budget if other criteria met (uncomment if wanted)
    # no_budget_qualified = df[(df['budget_num'] == 0) & df['location_match'] & df['keywords_match']]
    # qualified += no_budget_qualified.to_dict('records')
    
    print(f"Debug: {len(qualified)} qualified out of {len(df)} total (budgets >= ${MIN_BUDGET}, locations: {PREFERRED_LOCATIONS}).")
    
    df.to_csv('all_jobs.csv', index=False)
    pd.DataFrame(qualified).to_csv('qualified_leads.csv', index=False)
    return qualified

# Test: qualified = qualify_leads([{'title': 'Test Job', 'budget': '$60000', 'location': 'Remote', 'keywords_match': True}])