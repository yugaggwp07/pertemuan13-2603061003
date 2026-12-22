# Sumber: disusun sendiri, berangkat dari jawaban Gemini untuk prompt Langkah 2.
# Perubahan: merapikan menjadi skrip langsung yang mudah dijelaskan, memakai csv.DictReader, encoding="utf-8", int(), dan json.dump(..., ensure_ascii=False, indent=2).
import csv
import json

berkas_masuk = "kantin.csv"
berkas_keluar = "ringkasan.json"

ringkasan = []
total_pendapatan = 0

with open(berkas_masuk, "r", encoding="utf-8", newline="") as berkas:
    pembaca = csv.DictReader(berkas)
    for baris in pembaca:
        kode = baris["kode"].strip()
        menu = baris["menu"].strip()
        porsi_terjual = int(baris["porsi_terjual"].strip())
        harga = int(baris["harga"].strip())
        pendapatan = porsi_terjual * harga

        total_pendapatan += pendapatan
        ringkasan.append(
            {
                "kode": kode,
                "menu": menu,
                "porsi_terjual": porsi_terjual,
                "harga": harga,
                "pendapatan": pendapatan,
            }
        )
        print(f"{kode} | {menu}: {pendapatan}")

print(f"Total pendapatan: {total_pendapatan}")

with open(berkas_keluar, "w", encoding="utf-8") as keluar:
    json.dump(ringkasan, keluar, ensure_ascii=False, indent=2)
