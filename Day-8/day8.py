from math import isqrt, floor
debug = False
input = "vnjqwtdb"
passwordstart = 1683
passwordlength = 16
partTwoValue = 100000000000000
#input = "abcde"
#passwordstart = 60
#passwordlength = 8

def getKeyvalue(passwordstart, passwordlength, seed=input):
    count = 1
    seed = list(seed)
    while len(seed) < (passwordstart + passwordlength):
        b = []
        i=0
        while i < count:
            x = (count-1)+i
            b.append(seed[x])
            i+=1
        if debug:
            print(f"count: {count}")
            #print(f"Vorher Seed: {seed}")
            print(f"Vorher b: {b}")
        b.reverse()
        if debug:
            print(f"Reverse b: {b}")
        seed+=b
        #if debug:
            #print(f"Nachher Seed: {seed}")
        count+=1
    return seed


def calculateValue(position: int, input: list = "abcde"):
    p = position-1 #Hier schon -1 kann vlt zu Fehlern führen
    l = len(input)
    while p >= l:
        t = int(p - l)
        k = floor((isqrt(8*t+1)-1)/2+1)
        #k = (isqrt(8*t+1)-1)/2+1
        start = l + (k-1)*k/2
        j = p-start
        p = 2*k-2-j
    return input[int(p)]

def calculateCode(passstartposition, passlength, input):
    result = ""
    input = list(input)
    i=0
    while i < passlength:
        result+=calculateValue((passstartposition+i),input)
        i+=1
    return result

result = calculateCode(passwordstart, passwordlength,input)
result2 = calculateCode((passwordstart+partTwoValue),passwordlength, input)

print(f"Teil 1 mit der Länge {passwordlength}: {result}")
print(f"Teil 2 mit der Länge {passwordlength}: {result2}")