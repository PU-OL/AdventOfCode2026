import re
data = {}
target = "SHOVEL"
startname = []
debug = True

def calculate(key):
    try:
        if debug: print(key)
        if key == startname: return False
        relcords = data[key][0]
        value1 = data[data[key][2][0]][1]
        if value1 is None: return False
        x = 0
        y = 0
        if not data[key][2][1] == None:
            value2 = data[data[key][2][1]][1]
            if value2 is None: return False
            x = (value1[0] + value2[0])/2
            y = (value1[1] + value2[1])/2
        else:
            x = value1[0] + relcords[0]
            y = value1[1] + relcords[1]
        
        data[key][1] = (x,y)
        print(f"Erfolgreich mit {data[key]}")
        return True
    except:
        print(f"Fehler mit {data[key][2]} bei {data[key]}")
        return False
    

with open("testinput.txt", "r", encoding="utf-8") as f:
    for line in f:
        i = line.strip().split()
        relativcords = ()
        vorgaenger = ()
        startcords = ()
        nachfolger = []
        if debug: print(i) 
        if i[2] == "between":
            relativcords = (None, None)
            vorgaenger = (i[3], i[5])
        elif i[2] == "at":
            j = re.split(",", i[3])
            startcords = (int(j[0].replace("+","")), int(j[1].replace("+","")))
            relativcords = (None, None)
            vorgaenger = (None, None)
            startname.append(i[0])
        else:
            j = re.split(",", i[2])
            relativcords = (int(j[0].replace("+","")), int(j[1].replace("+","")))
            vorgaenger = (i[4], None)
            startcords = (None, None)
        data[i[0]] = [relativcords, startcords ,vorgaenger, nachfolger]
        #data[Name] = [relativecords(x,y), absolutecords(x,y), vorgaenger(Name, Name), nachfolger []]
        
for key in data:
    if key == startname:
        continue
    if data[key][2][0] == None:
        if data[key][2][1] == None:
            continue
    for value in data:
        if value == data[key][2][0] or value == data[key][2][1]:
            if not key in data[value][3]:
                data[value][3].append(key)
                
q = []
q2 = []
for names in startname:
    for i in data[names][3]:
        q.append(i)
print(q)

while changed:
    changed = False
    key = q.pop(0)
    
    
    if calculate(key):
        changed = True
        
        q2.append(key)
    if not data[key][3] == []:
        for i in data[key][3]:
            q.append(i)


if(debug):    
    print(data)
    print(data[target])
    print(data[startname])

print(data[target][1])