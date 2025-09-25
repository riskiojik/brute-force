import argparse
from vouchergen.gpt2_generator import generate_gpt2_codes
from vouchergen.ml_generator import generate_ml_codes
from vouchergen.pattern_generator import generate_pattern_codes

def main():
    parser = argparse.ArgumentParser(description="Voucher Code Generator CLI")
    parser.add_argument('--mode', choices=['gpt2', 'ml', 'pattern'], required=True,
                        help='Pilih mode generator: gpt2, ml, or pattern')
    parser.add_argument('--length', type=int, default=8, help='Panjang kode voucher')
    parser.add_argument('--attempts', type=int, default=20, help='Jumlah percobaan')
    parser.add_argument('--prefix', default='', help='Prefix kode voucher (opsional)')
    parser.add_argument('--model_path', default='./models/gpt2-local', help='Path model GPT-2 lokal')
    parser.add_argument('--pattern_file', default='data/learned_pattern.json', help='File JSON pola karakter (optional)')
    args = parser.parse_args()

    if args.mode == 'gpt2':
        generate_gpt2_codes(args.model_path, args.length, args.attempts)
    elif args.mode == 'ml':
        generate_ml_codes(args.length, args.attempts)
    elif args.mode == 'pattern':
        generate_pattern_codes(args.prefix, args.length, args.attempts, args.pattern_file)

if __name__ == "__main__":
    main()