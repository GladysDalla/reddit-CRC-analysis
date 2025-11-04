"""
Create a spreadsheet for manual thematic coding
"""

import json
import csv

# Load filtered data
with open('data/processed/relevant_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Prepare for coding
coding_data = []
for item in data:
    coding_row = {
        'id': item['id'],
        'date': item['created_utc'][:10],
        'subreddit': item['subreddit'],
        'type': item['type'],
        'title': item['title'],
        'text': item['text'][:500],  # Truncate for easier reading
        'score': item['score'],
        'theme_1': '',  # Manual coding column
        'theme_2': '',  # Manual coding column
        'theme_3': '',  # Manual coding column
        'notes': '',    # Manual notes column
    }
    coding_data.append(coding_row)

# Save as CSV for manual coding
output_file = 'data/coded/coding_sheet.csv'
with open(output_file, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=coding_data[0].keys())
    writer.writeheader()
    writer.writerows(coding_data)

print(f"✅ Created coding sheet: {output_file}")
print(f"   {len(coding_data)} posts ready for manual coding")
print("\nNext steps:")
print("1. Open coding_sheet.csv in Excel/Google Sheets")
print("2. Read each post and add themes in theme_1, theme_2, theme_3 columns")
print("3. Add notes in the notes column")
print("4. Save when done")