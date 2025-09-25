import argparse
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import random
import string
import re

def generate_gpt2(model_path, length, attempts):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(model_path, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(model_path, local_files_only=True)
    model.to(device)
    generated = set()
    chars = string.ascii_letters + string.digits
    for i in range(attempts):
        input_ids = tokenizer('', return_tensors="pt").input_ids.to(device)
        output = model.generate(
            input_ids,
            max_length=length,
            do_sample=True,
            temperature=1.5,
            top_k=80,
            top_p=0.98,
            pad_token_id=tokenizer.eos_token_id
        )
        result = tokenizer.decode(output[0], skip_special_tokens=True)
        voucher_pattern = rf"[a-zA-Z0-9]{{{length}}}"
        match = re.search(voucher_pattern, result)
        if match:
            code = match.group(0)
        else:
            result = re.sub(r"\W", "", result)
            code = (result[:length] if len(result) >= length else result + ''.join(random.choices(chars, k=length-len(result))))
        if code not in generated:
            generated.add(code)
            print(f"[{i+1}] {code}")
    print("Selesai. Total kode unik:", len(generated))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Voucher Generator GPT-2")
    parser.add_argument('--model_path', default='./gpt2-local', help='Path model GPT-2 lokal')
    parser.add_argument('--length', type=int, default=8, help='Panjang kode voucher')
    parser.add_argument('--attempts', type=int, default=20, help='Jumlah percobaan')
    args = parser.parse_args()
    generate_gpt2(args.model_path, args.length, args.attempts)