# brute_voucher

Voucher generator modular untuk berbagai kebutuhan, mendukung GPT-2, ML, Deep Learning, dan Online Pattern Learning.

## Struktur Folder
- `vouchergen/` : Source code utama aplikasi
- `models/gpt2-local/` : Model GPT-2 lokal
- `data/` : Data history, pattern, hasil validasi
- `tests/` : Unit test
- `config.yaml` : Config aplikasi

## Instalasi
```
pip install -r requirements.txt
```

## Jalankan CLI
```
python -m vouchergen.main --mode gpt2 --length 8 --attempts 20
python -m vouchergen.main --mode ml --length 8 --attempts 20
python -m vouchergen.main --mode pattern --length 8 --attempts 20 --pattern_file data/learned_pattern.json
```