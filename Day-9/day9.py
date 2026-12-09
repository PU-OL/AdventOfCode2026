data = []
correctValues = ["F","7","L","j","-","|","#"]
with open("input2.txt", "r", encoding="utf-8") as f:
    for line in f:
        x = list(line.strip())
        data.append(x)
    
changed = True
while changed:
    changed = False
    for line in data:
        valueindex = -1
        for value in line:
            valueindex+=1
            if value in correctValues: continue
            if valueindex == 0:
                print("Rand links")
            if valueindex == (len(line)-1):
                print("Rand rechts")
            
                 
print(data)