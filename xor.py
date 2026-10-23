import string

from pwn import xor  # type: ignore

charset = string.ascii_letters + string.digits

# Paste the complete hex string from your file here. It was cut off in the screenshot.
enc_flag = bytes.fromhex("36007b0a2a53295a1f2e273042302e167c551a39232644423b0e044f190f103c4f412f1030790327")
part_flag = b'THM{'

part_key = xor(enc_flag, part_flag)[:4]

#print(part_key)

for c in charset:
    key = part_key + c.encode()
    dec_flag = xor(enc_flag, key).decode()

    if dec_flag[-1] == '}':
        print(f"Key: {key.decode()}")
        print(f"Flag: {dec_flag}")