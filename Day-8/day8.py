debug = False
#seed = "vnjqwtdb"
#passwordstart = 1683
#passwordlength = 16
seed = "abcde"
passwordstart = 60
passwordlength = 8

count = 0
seed = list(seed)
while len(seed) < (passwordstart + passwordlength):
    b = []
    i=0
    while (i+count) < (count+count):
        b.append(seed[i])
        i+=1
    if debug:
        print(seed)
        print(b)
    b.reverse()
    if debug:
        print(b)
        print(seed)
    seed+=b
    if debug:
        print(seed)
        print(count)
    count+=1

result = ""
i=0
while (passwordstart+i) < (passwordstart+passwordlength):
    result+= str(seed[i])
    if debug: print(str(seed[i]))
    i+=1

print(f"Teil 1 mit der Länge {passwordlength}: {result}")