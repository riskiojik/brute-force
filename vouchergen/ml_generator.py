import random
import string
from collections import defaultdict, Counter

def generate_ml_codes(length, attempts):
    position_stats = defaultdict(Counter)
    charsets = string.ascii_letters + string.digits
    generated = set()
    print("Generating ML/statistik vouchers:")
    for i in range(1, attempts+1):
        while True:
            code = ''.join([random.choice(charsets) for _ in range(length)])
            if code not in generated:
                generated.add(code)
                break
        # Dummy validasi (ML bisa diganti)
        if '7' in code or 'A' in code:
            status = "✔ Valid"
            for pos, char in enumerate(code):
                position_stats[pos][char] += 3
        else:
            status = "✖ Invalid"
            for pos, char in enumerate(code):
                position_stats[pos][char] += 1
        print(f"[{i}] {status}: {code}")
    print("Selesai.")