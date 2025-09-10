s=input().strip()

hasil = 1
for i in s:
    if i.isalpha():
        nilai = ord(i.lower()) - ord('a') + 1
        hasil *= nilai
    elif i.isdigit():
        hasil *= int(i)
print(hasil)