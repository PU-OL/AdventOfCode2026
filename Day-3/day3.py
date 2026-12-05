data = [] #data --> aus listen an zeilen
with open("input3.txt", "r", encoding="utf-8") as f:
    for line in f:
        a = list(line)
        x = []
        for i in a:
            if not i == "\n":
                x.append(i)
        data.append(x)

quadrat = 0
rotatedQuadrat = 0
loopcount = 1
print(len(data)*len(data[0]))
for y, zeile in enumerate(data):
    for x, zeichen in enumerate(zeile):
        if zeichen == "#":
            count = 1
            
            # Finde Quadtrae an den Eckpositionen (working)
            while x+count < len(zeile):
                if (y+count) < len(data):
                    if (x+count) < len(data[y+count]):
                        if (data[y+count][x]) == "#" and (data[y+count][x+count]) == "#" and (data[y][x] == "#") and (data[y][x+count]) == "#":
                            quadrat+=1
                count+=1
            
            #Finde Schräge Quadrate (not working) enlessloop
            ycount = 0
            xcount = 0
            while y+ycount < len(data):
                xcount = 0
                while x+xcount < len(zeile):
                    print(loopcount)
                    try:
                        if data[y][x] == "#" and data[y+ycount][x+xcount] == "#":
                            if data[y+xcount][x+ycount] == "#" and data[y-xcount][x+ycount] == "#":
                                rotatedQuadrat+=1
                    except:
                        delta = 0
                    xcount+=1
                    loopcount+=1
                ycount+=1


print(quadrat)
print(rotatedQuadrat/4)
print(quadrat+(rotatedQuadrat/4))