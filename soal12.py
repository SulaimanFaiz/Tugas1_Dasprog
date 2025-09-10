x = input().strip()
y = input().strip()

cocok = False
for n in range(1, 27):
    teks = ""
    for huruf in x:
        if huruf.isalpha():
            if huruf.islower():
                teks += chr((ord(huruf) - ord('a') + n) % 26 + ord('a'))
            else:
                teks += chr((ord(huruf) - ord('A') + n) % 26 + ord('A'))
        else:
            teks += huruf
    hasil = teks[::-1]
    if hasil == y:
        print(f"Silahkan berjalan sejauh {n} Meter")
        cocok = True
        break

if not cocok:
    print("Mending pulang aja")
