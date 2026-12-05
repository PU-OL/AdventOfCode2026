data = []
vars = ["r", "o", "y", "g", "b", "v"]
result = []

with open("input.txt", "r", encoding="utf-8") as f:
    for line in f:
        a = list(line)
        x = []
        for i in a:
            if not i == "\n":
                if i == "?":
                    x.append("x")
                else:
                    x.append(i)
        data.append(x)

for code in data:
    allx = True
    for value in code:
        if value == "x" and allx:
            continue
        elif value != "x" and allx:
            allx = False
    if allx:
        result.append([vars[0]])

countResults = 0
for i in result:
    countResults+=len(i) 
print(result)
print(countResults)