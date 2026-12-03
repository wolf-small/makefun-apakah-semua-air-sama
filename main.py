import os

ENTRY = "Tidak: air hujan gratis, air mineral bayar — bedanya bukan di airnya, tapi di botol dan gengsinya."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
