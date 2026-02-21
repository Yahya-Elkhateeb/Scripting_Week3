from ff import *
import re

# https://freedict.org/freedict-database.json

counter = 0
for i in ertug:
    print(i['date'])
    counter += 1
    print(counter)

cnt = 0
for i in ertug:
    print(type(i))
    try:
        x = i['status']
        print(type(x))
        if x.startswith("big"):
            cnt += 1
            print(i)
            with open("Emkin.txt", "a", encoding='utf8') as f:
                f.write(str(i))
        else:
            pass
    except:
        pass
    print(cnt)
