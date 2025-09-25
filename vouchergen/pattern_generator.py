import random
import string
import json
from collections import defaultdict, Counter

def generate_pattern_codes(prefix, length, attempts, pattern_file):
    # Load pola jika ada
    try:
        with open(pattern_file, 'r') as f:
            pattern = json.load(f)
    except Exception:
        pattern = {}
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

    def generate_code(prefix, length):
        code = [''] * length
        for i, c in enumerate(prefix):
            if i < length:
                code[i] = c
        for i in range(length):
            if code[i] == '':
                code[i] = pick_char(i)
        return ''.join(code)

    generated = set()
    print("Generating pattern-learning vouchers:")
    for i in range(1, attempts+1):
        while True:
            code = generate_code(prefix, length)
            if code not in generated:
                generated.add(code)
                break
        if '7' in code or 'A' in code:
            status = "✔ Valid"
            for pos, char in enumerate(code):
                position_stats[pos][char] += 3
        else:
            status = "✖ Invalid"
            for pos, char in enumerate(code):
                position_stats[pos][char] += 1
        print(f"[{i}] {status}: {code}")
    learned_pattern = {pos: dict(counter) for pos, counter in position_stats.items()}
    with open("data/learned_pattern.json", "w") as f:
        json.dump(learned_pattern, f, indent=2)
    print("Selesai. Pola belajar di data/learned_pattern.json")