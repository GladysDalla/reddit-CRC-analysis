"""
Filter data for relevance - keeps posts mentioning protocol challenges
"""

import json
import glob
import os

# Load latest data
data_files = glob.glob('data/raw/reddit_data_*.json')
latest_file = max(data_files, key=os.path.getctime)

with open(latest_file, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Relevance keywords (posts mentioning these are likely relevant)
RELEVANT_KEYWORDS = [
    'protocol',
    'unclear',
    'confus',
    'interpret',
    'complex',
    'difficult',
    'understand',
    'amendment',
    'deviation',
    'eligibility',
    'inclusion',
    'exclusion',
    'criteria',
    'sponsor',
    'clarif'
]

IRRELEVANT_KEYWORDS = [
    'salary',
    'pay',
    'job',
    'hiring',
    'resume',
    'interview',
    'career'
]

def is_relevant(item):
    """Check if post is relevant to protocol interpretation"""
    text = (item['title'] + ' ' + item['text']).lower()
    
    # Skip if irrelevant keywords
    if any(keyword in text for keyword in IRRELEVANT_KEYWORDS):
        return False
    
    # Keep if relevant keywords
    if any(keyword in text for keyword in RELEVANT_KEYWORDS):
        return True
    
    return False

# Filter data
relevant_data = [item for item in data if is_relevant(item)]

print(f"Original: {len(data)} items")
print(f"Relevant: {len(relevant_data)} items")
print(f"Filtered out: {len(data) - len(relevant_data)} items")

# Save filtered data
output_file = 'data/processed/relevant_data.json'
os.makedirs('data/processed', exist_ok=True)

with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(relevant_data, f, indent=2, ensure_ascii=False)

print(f"\n✅ Saved filtered data to: {output_file}")

# Also save as CSV
import csv
csv_file = 'data/processed/relevant_data.csv'
if relevant_data:
    keys = relevant_data[0].keys()
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(relevant_data)
    print(f"✅ Saved CSV to: {csv_file}")