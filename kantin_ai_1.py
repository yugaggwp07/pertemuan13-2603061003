# Sumber: jawaban AI untuk prompt Langkah 1 ("buatkan program python untuk baca file csv")
import csv

with open("kantin.csv", "r", encoding="utf-8", newline="") as berkas:
    pembaca = csv.DictReader(berkas)
    for baris in pembaca:
        print(baris)
