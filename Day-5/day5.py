from collections import deque

part2 = True   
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

def checkDigits(value, changedvalue):
    if part2:
        d = 9999
        if changedvalue > d:
            return value
    return changedvalue

def main():
    operations = {
        "appendnine": appendnine,
        "appendFour": appendFour,
        "replaceZeroToThree": replaceZeroToThree,
        "replaceOneToNine": replaceOneToNine,
        "divideThree": divideThree,
        "bksp": bksp,
        "octal": octal,
        "multiplySix": multiplySix,
        "multiplySeven": multiplySeven
    }

    maxdepth = 3

    Q = deque([(0, 0)])
    visited = set()
    resultvalue = 0

    while Q:
        d, value = Q.popleft()

        if value in visited:
            continue

        visited.add(value)
        resultvalue += value

        if not part2:
            if d >= maxdepth:
                continue

        for method in methods:
            newvalue = checkDigits(value, operations[method](value))

            if newvalue not in visited:
                Q.append((d + 1, newvalue))

    print(len(visited))
    print(resultvalue)
    
main()