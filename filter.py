# filter.py
import pandas as pd
from config import MIN_BUDGET, PREFERRED_LOCATIONS

def qualify_leads(jobs):
    df = pd.DataFrame(jobs)
    if df.empty:
        return []
    
    # Parse budget (assume format like "$500-1000" -> extract min)
    def parse_budget(budget_str):
        if not budget_str or budget_str == 'N/A':
            return 0
        # Simple regex-like parse; adapt as needed
        if '-' in budget_str:
            return int(budget_str.split('-')[0].replace('$', '').replace(',', ''))
        return int(budget_str.replace('$', '').replace(',', ''))
    
    df['budget_num'] = df['budget'].apply(parse_budget)
    df['location_match'] = df['location'].apply(lambda loc: any(pref in loc for pref in PREFERRED_LOCATIONS))
    
    qualified = df[
        (df['budget_num'] >= MIN_BUDGET) &
        (df['location_match']) &
        (df['keywords_match'])
    ].to_dict('records')
    
    # Save to CSV
    df.to_csv('all_jobs.csv', index=False)
    pd.DataFrame(qualified).to_csv('qualified_leads.csv', index=False)
    return qualified

# Test: qualified = qualify_leads([{'title': 'MERN Job', 'budget': '$600', 'location': 'US', 'keywords_match': True}])