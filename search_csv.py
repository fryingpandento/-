
import csv

filename = 'g:\\マイドライブ\\卒業要件チェッカー\\kdb_20260216005844.csv'
search_term = '学士基盤'

try:
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if any(search_term in cell for cell in row):
                print(f"Match found in row {i}: {row}")
                if i > 20: break 
except UnicodeDecodeError:
    print("UTF-8 failed, trying Shift-JIS")
    with open(filename, 'r', encoding='shift_jis') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if any(search_term in cell for cell in row):
                print(f"Match found in row {i}: {row}")
                if i > 20: break
