import pandas as pd
import json

# Read your Excel file (headers are in row 0)
df = pd.read_excel('estimates.xlsx', header=0)

# Convert to JSON format
estimates_data = []

for _, row in df.iterrows():
    estimate = {
        "cloud_provider": str(row['Cloud Provider']),
        "resource": str(row['Resource']),
        "time_hours": float(row['Time (hours)']),
        "complexity": str(row['Complexity']),
        "notes": str(row['Notes'])
    }
    estimates_data.append(estimate)

# Create knowledge base text for each estimate
knowledge_base = []
for est in estimates_data:
    text = f"""Resource: {est['resource']}
Cloud Provider: {est['cloud_provider']}
Implementation Time: {est['time_hours']} hours
Complexity: {est['complexity']}
Notes: {est['notes']}
---"""
    knowledge_base.append(text)

# Save as JSON
output = {
    "estimates": estimates_data,
    "knowledge_base_text": "\n\n".join(knowledge_base)
}

with open('estimates_data.json', 'w') as f:
    json.dump(output, f, indent=2)

print("✅ Conversion complete! File saved as 'estimates_data.json'")
print(f"📊 Total estimates: {len(estimates_data)}")