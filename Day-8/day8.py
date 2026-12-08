from math import isqrt, floor
debug = False
input = "vnjqwtdb"
passwordstart = 1683
passwordlength = 16
partTwoValue = 100000000000000
#seed = "abcde"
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

seed1 = getKeyvalue(passwordstart, passwordlength)
#seed2 = getKeyvalue((passwordstart+partTwoValue),passwordlength)

result = ""
i=0
while i < passwordlength:
    x = (passwordstart-1) + i
    result+= str(seed1[x])
    i+=1
result2 = ""
i=0
#while i < passwordlength:
#    x = ((passwordstart + partTwoValue)-1) + i
#    result2+= str(seed2[x])
#    i+=1

print(f"Teil 1 mit der Länge {passwordlength}: {result}")
print(f"Teil 2 mit der Länge {passwordlength}: {result2}")

def calculateValue(targetlength: int, position: int, input: list = "abcde"):
    charlength = int(0)
    charlength = int(len(input)+targetlength*(targetlength+1)/2)
    if charlength < position > charlength:
        ValueError("Invalid position")
    
    p = position-1 #Hier schon -1 kann vlt zu Fehlern führen
    
    while p >= len(input):
        t = p - len(input)
        k = floor((isqrt(8*t+1)-1)/2+1)
        start = len(input) + (k-1)*k/2
        j = p-start
        p = 2*k-2-j
    
    return input[p]

#def calculateCode()

calculateValue(100,42)