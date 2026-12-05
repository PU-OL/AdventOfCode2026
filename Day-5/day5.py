from itertools import product

part2 = True   
results = {}
methods = ["appendnine", "appendFour", "replaceZeroToThree", "replaceOneToNine", "divideThree",  "bksp", "octal", "multiplySix", "multiplySeven"]

def multiplySeven(value):
    return value*7

def multiplySix(value):
    return value*6

def appendFour(value):
    return (value*10)+4

def appendnine(value):
    return (value*10)+9

def divideThree(value):
    return value//3

def replaceOneToNine(value):
    a = list(str(value))
    c = ""
    for b in a:
       if b == "1":
        c+="9"
       else:
        c+=b 
    return int(c)

def replaceZeroToThree(value):
    a = list(str(value))
    c = ""
    for b in a:
       if b == "0":
        c+="3"
       else:
        c+=b 
    return int(c)

def bksp(value):
    return value//10

def octal(value):
    a = []
    c = int(value)
    r = int(0)
    
    if value == 0:
        return int(0)
    
    while c != 0:
        r = int(c%8)
        c = int(c//8)
        a.append(r)
    
    a.reverse()
    d = ""
    for b in a:
        d+=str(b)
    return int(d)    

def checkvalue(x):
    value = 0
    for y in x:
        if y == "octal":
            value = checkDigits(value,octal(value))            
        if y == "bksp":
            value = checkDigits(value,bksp(value))
        if y == "replaceZeroToThree":
            value = checkDigits(value,replaceZeroToThree(value))
        if y == "replaceOneToNine": 
            value = checkDigits(value,replaceOneToNine(value))
        if y == "divideThree": 
            value = checkDigits(value,divideThree(value))            
        if y == "appendnine":
            value = checkDigits(value,appendnine(value))
        if y == "appendFour":
            value = checkDigits(value,appendFour(value))          
        if y == "multiplySix":
            value = checkDigits(value,multiplySix(value))            
        if y == "multiplySeven":
            value = checkDigits(value,multiplySeven(value))                
    return int(value)

def checkDigits(value, changedvalue):
    if part2:
        d = 9999
        if changedvalue > d:
            return value
    return changedvalue

def main():
    if part2:
        e = 10
    else:
        e = 4

    for r in range(1, e):
        for x in product(methods, repeat=r):
            a = int(checkvalue(list(x)))
            results[a] = results.get(a, 0) + 1

    resultvalue = 0
    for y in results.keys():
        resultvalue+= y
        resultvalue = int(resultvalue)

    count = 0
    for y in results:
        count += int(results[y])

    print(count)    
    #print(results)
    print(resultvalue)
    
main()