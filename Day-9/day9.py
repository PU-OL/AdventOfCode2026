data = []
correctValues = ["F","7","L","j","-","|","#"]
with open("input2.txt", "r", encoding="utf-8") as f:
    for line in f:
        x = list(line.strip())
        data.append(x)

firstrun = True
changed = True
runs = 0
while changed:
    changed = False
    print("---------------------------")
    print(f"New run number: {runs}")
    print("---------------------------")
    lineindex = -1
    for line in data:
        lineindex+=1
        valueindex = -1
        for value in line:
            valueindex+=1
            nachbarn = [] #oben, unten, links, rechts
            
            if value in correctValues:
                continue
            
            if not lineindex == 0:
                nachbarn.append(data[lineindex-1][valueindex])
            else: nachbarn.append(None)
            if not lineindex == (len(data)-1):
                nachbarn.append(data[lineindex+1][valueindex])
            else: nachbarn.append(None)
            if not valueindex == 0:
                nachbarn.append(data[lineindex][valueindex-1])
            else: nachbarn.append(None)
            if not valueindex == (len(line)-1):
                nachbarn.append(data[lineindex][valueindex+1])
            else: nachbarn.append(None)
            
            if firstrun:
                #Check corner
                if nachbarn[0] == None :
                    if nachbarn[2] == None:
                        print("Corner F")
                        data[lineindex][valueindex] = "F"
                        changed = True
                        continue
                    elif nachbarn[3] == None:
                        print("Corner 7")
                        data[lineindex][valueindex] = "7"
                        changed = True
                        continue
                elif nachbarn[1] == None:
                    if nachbarn[2] == None:
                        print("Corner L")
                        data[lineindex][valueindex] = "L"
                        changed = True
                        continue
                    elif nachbarn[3] == None:
                        print("Corner J")
                        data[lineindex][valueindex] = "J"
                        changed = True
                        continue
            
            if nachbarn[0] == "." or nachbarn[0] == None:
                if nachbarn[1] == "." or nachbarn[1] == None:
                    if nachbarn[2] == "." or nachbarn[2] == None:
                        if nachbarn[3] == "." or nachbarn[3] == None:
                            print(f"Nachbarn {nachbarn} nicht brauchbar")
                            continue
            
            #Check above
            if nachbarn[0] == "|" or nachbarn[0] == "7" or nachbarn[0] == "F":
                if nachbarn[2] == "-" or nachbarn[3] == "F" or nachbarn[3] == "L" or nachbarn[3] == "|":
                    print("J")
                    data[lineindex][valueindex] = "J"
                    changed = True
                    continue
                elif nachbarn[3] == "-" or nachbarn[2] == "7" or nachbarn[2] == "J" or nachbarn[2] == "|":
                    print("L")
                    data[lineindex][valueindex] = "L"
                    changed = True
                    continue
                elif nachbarn[1] == "|" or nachbarn[1] == "L" or nachbarn[1] == "J":
                    print("|")
                    data[lineindex][valueindex] = "|"
                    changed = True
                    continue
                elif nachbarn[1] == "#" or nachbarn[1] == None:
                    print("7 or F")
                else:
                    continue
                changed = True
            #Check below
            elif nachbarn[1] == "|" or nachbarn[1] == "L" or nachbarn[1] == "J":
                if nachbarn[2] == "-" or nachbarn[3] == "F" or nachbarn[3] == "|" or nachbarn[3] == "L":
                    print("7")
                    data[lineindex][valueindex] = "7"
                    changed = True
                    continue
                elif nachbarn[3] == "-" or nachbarn[2] == "7" or nachbarn[2] == "|" or nachbarn[2] == "J":
                    print("F")
                    data[lineindex][valueindex] = "F"
                    changed = True
                    continue
                elif nachbarn[0] == "|" or nachbarn[0] == "7" or nachbarn[0] == "F":
                    print("|")
                    data[lineindex][valueindex] = "|"
                    changed = True
                    continue
                elif nachbarn[0] == "#" or nachbarn[0] == None:
                    print("L or J")
                else: 
                    continue
            #print(nachbarn)
    firstrun = False
    runs+=1
    if runs < 100:
        break
            
for i in data:
    x = ""
    for j in i:
         x+=str(j)
    print(x)
#print(data)