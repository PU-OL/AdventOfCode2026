data = []
correctValues = ["F","7","L","j","-","|","#"]
with open("input2.txt", "r", encoding="utf-8") as f:
    for line in f:
        x = list(line.strip())
        data.append(x)
    
changed = True
while changed:
    changed = False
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
            
            if nachbarn[0] == "." or nachbarn[0] == None:
                if nachbarn[1] == "." or nachbarn[1] == None:
                    if nachbarn[2] == "." or nachbarn[2] == None:
                        if nachbarn[3] == "." or nachbarn[3] == None:
                            print(f"Nachbarn {nachbarn} nicht brauchbar")
                            continue
            #changed = True
            print(nachbarn)
            
                 
print(data)