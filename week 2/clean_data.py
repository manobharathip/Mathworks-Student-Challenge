import csv

def read_data(filename):
    with open(filename, newline="") as f:
        return list(csv.DictReader(f))

def clean(rows):
    cleaned, seen = [], set()
    for row in rows:
        row = {key: value.strip() for key, value in row.items()}
        row["department"] = row["department"].upper()
        if not row["marks"].isdigit():
            print("Removed (missing/invalid marks):", row["name"])
        elif row["id"] in seen:
            print("Removed (duplicate):", row["name"])
        else:
            seen.add(row["id"])
            cleaned.append(row)
    return cleaned

rows = read_data("students.csv")
print("Columns:", list(rows[0].keys()))
print("Rows before cleaning:", len(rows))
for r in rows:
    print(r,"\n")

result = clean(rows)
print("Rows after cleaning:", len(result))
for r in result:
    print(r,"\n")

with open("cleaned_students.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=result[0].keys())
    writer.writeheader()
    writer.writerows(result)
print("Saved cleaned_students.csv")