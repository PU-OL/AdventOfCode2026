import re
data = {}
target = "SHOVEL"
target2 = "X"
startname = []
debug = False   #(17140.0, 14715.0)

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        i = line.strip().split()
        relativcords = ()
        vorgaenger = ()
        startcords = ()
        if debug: print(i) 
        if i[0] in data:
            continue
        if i[2] == "between":
            relativcords = None
            startcords = None
            vorgaenger = (i[3], i[5])
        elif i[2] == "at":
            j = re.split(",", i[3])
            startcords = (int(j[0].replace("+","")), int(j[1].replace("+","")))
            relativcords = None
            vorgaenger = None
            startname.append(i[0])
        else:
            j = re.split(",", i[2])
            relativcords = (int(j[0].replace("+","")), int(j[1].replace("+","")))
            vorgaenger = (i[4], None)
            startcords = None
        data[i[0]] = [relativcords, startcords ,vorgaenger]
        #data[Name] = [relativecords(x,y), absolutecords(x,y), vorgaenger(Name, Name)]
        
changed = True
while changed:
    changed = False
    
    for key in data:
        if debug: print(f"Try {key}: {data[key]}")
        if data[key][1] is not None:
            continue
        vorgaenger = data[key][2]
        if vorgaenger is None or vorgaenger[0] not in data or (vorgaenger[1] not in data and vorgaenger[1] is not None):
            continue
        vorgaenger1 = data[vorgaenger[0]][1]
        if vorgaenger1 is None:
            continue           
        relcords = data[key][0] 
        if relcords is None:
            vorgaenger2 = data[vorgaenger[1]][1]
            if vorgaenger2 is None:
                continue
            x = (vorgaenger1[0] + vorgaenger2[0]) / 2
            y = (vorgaenger1[1] + vorgaenger2[1]) / 2
        else:
            x = vorgaenger1[0] + relcords[0]
            y = vorgaenger1[1] + relcords[1]
        data[key][1] = (x,y)
        print(f"Changed {key}: {data[key]}")
        changed = True


if(debug):    
    print(data)
    print(data[target])
    print(startname)
print(f"Lösung Teil 1: {data[target][1]}")
print(f"Lösung Teil 2: {data[target2][1]}")