with open("kantin.csv", "r", encoding="utf-8") as f:
    print("utf-8 :", f.read().splitlines()[3])

with open("kantin.csv", "r", encoding="cp1252") as f:
    print("cp1252:", f.read().splitlines()[3])
