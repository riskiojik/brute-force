import argparse
import random
import string
import json
from collections import defaultdict, Counter

parser = argparse.ArgumentParser(description="ML/DL Voucher Generator")
parser.add_argument('--length', type=int, default=8, help='Total panjang kode voucher')
parser.add_argument('--attempts', type=int, default=20, help='Jumlah percobaan')
parser.add_argument('--pattern_file', default='', help='File JSON pattern awal (opsional)')
args = parser.parse_args()

def load_pattern(file_path):
    if not file_path:
        return {}
    with open(file_path, 'r') as f:
        return json.load(f)

pattern = load_pattern(args.pattern_file)
position_stats = defaultdict(Counter)
charsets = {
    'digits': string.digits,
    'upper': string.ascii_uppercase,
    'lower': string.ascii_lowercase,
    'letters': string.ascii_letters,
    'upper_digits': string.ascii_uppercase + string.digits,
    'all': string.ascii_letters + string.digits
}

def pick_char(pos):
    counter = position_stats[pos]
    if counter:
        chars, weights = zip(*counter.items())
        total = sum(weights)
        probs = [w/total for w in weights]
        return random.choices(chars, probs)[0]
    else:
        charset_type = pattern.get(str(pos), 'upper_digits')
        return random.choice(charsets[charset_type])

def generate_code(length):
    return ''.join([pick_char(i) for i in range(length)])

generated = set()
print("Generating ML/DL vouchers:")

for i in range(1, args.attempts + 1):
    while True:
        code = generate_code(args.length)
        if code not in generated:
            generated.add(code)
            break

    dummy_value = random.randint(100000, 999999)

    # Dummy validasi (ML/DL bisa ganti)
    if '7' in code or 'A' in code:
        status = "✔ Valid"
        for pos, char in enumerate(code):
            position_stats[pos][char] += 3
        with open("valid_member.txt", "a") as f:
            f.write(f"{code} | {dummy_value}\n")
    else:
        status = "✖ Invalid"
        for pos, char in enumerate(code):
            position_stats[pos][char] += 1

    print(f"[{i}] {status}: {code} | {dummy_value}")

learned_pattern = {pos: dict(counter) for pos, counter in position_stats.items()}
with open("learned_pattern.json", "w") as f:
    json.dump(learned_pattern, f, indent=2)

print("Selesai. Hasil tersimpan di valid_member.txt dan pola belajar di learned_pattern.json")