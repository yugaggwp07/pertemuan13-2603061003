# Sumber: jawaban Gemini untuk prompt Langkah 2, tanpa perubahan
import csv
import json


def hitung_ringkasan(path_csv="kantin.csv"):
    daftar_menu = []
    total_pendapatan = 0

    with open(path_csv, "r", encoding="utf-8", newline="") as berkas:
        pembaca = csv.DictReader(berkas)
        for baris in pembaca:
            porsi = int(baris["porsi_terjual"])
            harga = int(baris["harga"])
            pendapatan = porsi * harga
            total_pendapatan += pendapatan

            daftar_menu.append(
                {
                    "kode": baris["kode"],
                    "menu": baris["menu"],
                    "porsi_terjual": porsi,
                    "harga": harga,
                    "pendapatan": pendapatan,
                }
            )
            print(f"{baris['kode']} - {baris['menu']}: {pendapatan}")

    print(f"Total pendapatan: {total_pendapatan}")
    return daftar_menu, total_pendapatan


def main():
    daftar_menu, _ = hitung_ringkasan("kantin.csv")
    with open("ringkasan.json", "w", encoding="utf-8") as keluar:
        json.dump(daftar_menu, keluar, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
