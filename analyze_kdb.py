
import csv
import sys

filename = 'g:\\マイドライブ\\卒業要件チェッカー\\kdb_20260216005844.csv'

try:
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        col_idx = 16
        if len(header) <= col_idx:
            print(f"Header too short: {len(header)}")
            sys.exit(1)
        
        counts = {}
        for row in reader:
            if len(row) > col_idx:
                val = row[col_idx]
                if val:
                    counts[val] = counts.get(val, 0) + 1
        
        # Print top 50 strictly to check for keywords
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        for k, v in sorted_counts[:50]:
            print(f"{k}: {v}")

        # Also specifically check for "基盤"
        print("\n--- '基盤' in Column 16 ---")
        for k in counts:
            if "基盤" in k:
                print(f"{k}: {counts[k]}")

except Exception as e:
    print(e)
