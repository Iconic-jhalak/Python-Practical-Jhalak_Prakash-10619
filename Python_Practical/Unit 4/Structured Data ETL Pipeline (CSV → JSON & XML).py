import csv
import json
import xml.etree.ElementTree as ET

# 1. Create sample CSV with 10 records
rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["S01", "Aarav", "CSE", 88, "Active"],
    ["S02", "Diya", "ECE", 74, "Active"],
    ["S03", "Rohan", "CSE", 92, "Active"],
    ["S04", "Meera", "ME", 65, "Inactive"],
    ["S05", "Kabir", "ECE", 81, "Active"],
    ["S06", "Ananya", "CSE", 79, "Active"],
    ["S07", "Vihaan", "ME", 70, "Active"],
    ["S08", "Sana", "ECE", 95, "Active"],
    ["S09", "Arjun", "CSE", 68, "Inactive"],
    ["S10", "Nisha", "ME", 84, "Active"],
]

with open("students.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)

# 2. Read CSV & compute summary stats
records = []
branch_counts = {}
scores = []

with open("students.csv", "r") as f:
    for row in csv.DictReader(f):
        row["Score"] = float(row["Score"])
        records.append(row)
        scores.append(row["Score"])
        b = row["Branch"]
        branch_counts[b] = branch_counts.get(b, 0) + 1

summary = {
    "mean": round(sum(scores) / len(scores), 2),
    "min": min(scores),
    "max": max(scores),
    "count_per_group": branch_counts,
}

# 3. Filter records meeting threshold (Score >= 75)
threshold = 75
filtered = [r for r in records if r["Score"] >= threshold]

# 4a. Export to formatted JSON
with open("output.json", "w") as f:
    json.dump({"summary": summary, "threshold": threshold, "filtered_records": filtered}, f, indent=4)

# 4b. Export to structured XML
root = ET.Element("Report", threshold=str(threshold))
stats_el = ET.SubElement(root, "Summary")
for k in ("mean", "min", "max"):
    ET.SubElement(stats_el, k).text = str(summary[k])

recs_el = ET.SubElement(root, "FilteredRecords")
for r in filtered:
    rec_el = ET.SubElement(recs_el, "Student", id=r["ID"])
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(rec_el, key).text = str(r[key])

tree = ET.ElementTree(root)
ET.indent(tree, space="  ")
tree.write("output.xml", encoding="utf-8", xml_declaration=True)

# 4c. Export to styled HTML table report
html_rows = ""
for r in filtered:
    html_rows += f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>\n"

html = f"""<!DOCTYPE html>
<html>
<head>
<style>
  body {{ font-family: Arial, sans-serif; margin: 24px; }}
  table {{ border-collapse: collapse; width: 70%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background: #222; color: #fff; }}
</style>
</head>
<body>
  <h2>Filtered Student Report (Score >= {threshold})</h2>
  <p>Mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']} | Group Counts: {summary['count_per_group']}</p>
  <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    {html_rows}
  </table>
</body>
</html>
"""

with open("report.html", "w") as f:
    f.write(html)

print("ETL Complete: students.csv -> output.json, output.xml, report.html")