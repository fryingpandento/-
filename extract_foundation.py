
import csv
import json

files = [
    'g:\\マイドライブ\\卒業要件チェッカー\\学士基盤.csv',
    'g:\\マイドライブ\\卒業要件チェッカー\\学士基盤2.csv'
]

subjects = set()

for filename in files:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            # Find header row index
            header_row = -1
            rows = list(reader)
            for i, row in enumerate(rows):
                if len(row) > 1 and row[1] == '科目名':
                    header_row = i
                    break
            
            if header_row != -1:
                for i in range(header_row + 1, len(rows)):
                    row = rows[i]
                    if len(row) > 1 and row[1]:
                        subjects.add(row[1])
            else:
                print(f"Header not found in {filename}")

    except Exception as e:
        print(f"Error reading {filename}: {e}")

# Output as JS array
js_array = json.dumps(list(subjects), ensure_ascii=False)
with open('foundation_data.js', 'w', encoding='utf-8') as f:
    f.write(f"const FOUNDATION_SUBJECTS = {js_array};")

print(f"Written {len(subjects)} subjects to foundation_data.js")
