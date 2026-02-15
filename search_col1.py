
import csv

filename = 'g:\\マイドライブ\\卒業要件チェッカー\\kdb_20260216005844.csv'
search_term = '基盤'

try:
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if len(row) > 1 and search_term in row[1]:
                print(f"Match in Col 1: {row[1]}")
                if i > 2000: break # Just check first chunk
except Exception as e:
    print(e)
