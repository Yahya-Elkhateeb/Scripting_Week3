# File Handling, Dosya Okuma ve Yazma ile ilgili python kodu
try:
    f = open("Emkin.txt", "x")
#   Bunu dosyayı açarken kullanıyoruz,
#   "r" read, "a" append, "w" write, "x" create
except:
    print("You already have a file named this.")

for i in range(20):
    with open("Emkin.txt", "a", encoding='utf8') as f:
        f.write("\nHamza")

f = open("Emkin.txt", "r", encoding='utf8')
print(f.read())

arr = []
arr = "Hamza Irmak Irmak Irmak Irmak Irmak Irmak Irmak Irmak " \
      "Irmak Irmak Irmak Irmak Irmak Irmak Irmak Irmak Irmak " \
      "Irmak Irmak Irmak Hamza "

newStr = arr.split(" ")
for i in newStr:
    print(i)

# regEx Homework Oku
import re

# https://freedict.org/freedict-database.json
