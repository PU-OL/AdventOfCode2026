waypoint = ["r","o","y","g","b","v"]
code = list("ogovovbbvooobbvorgogbgvrovgogvgvrgvggvrgvbrbvvgroooooooovvgrvgvggoboobgggobrvgooogggoogobbvogggobvovoggvgogvrogrogobbboggvogooggogobogvggbvgovoobgvggoooobrrrorovggoorgogggooovooogvbvgrgrgrobovrgvggbbborgvgbvogovvogvvvvogvvrorbgvbvvgbrvrgobvbvvoogvbvvvvrovrggvbvobgovgogovovbbggrrggvvvggggggovgbrgoogbrrgoooorvgvgbgorrogobbobrgvbogovgogrgvgovrovogvovgoorobrovbbgoggvvgorvoorogggooogovrbroogobrovvgggrobrvvoogrvgoogvgoggoobogovvggvvbogbgboooogrogoovogrovgoggogvbovogvooobvggggrobgovrgggovogogggobggbovrobrgovobggvgrvovobgvvbgvrvbvoovogvogobvgrgovogvooggbovobvggvorrgvrgovogrvbgogvvbbrbovrrovgvgbovggrbgrgborgbvovoobovgboogroogrvrgobogrbvoovggoogvoovvovgbovgogobgvvvrbgbgrvgoooovorvvbbrrroobogogvbvgbvooggrgvvggvrvrorbvgvooggrbbrogbovvbgoggovvgobobrbvgvoboggbgogovgoobvvgooooobovoobvgrbgroggorovvgoggogvororvggbrrbbvrvorogoorvrgorbrvrgrgboovvoroorrvrrgogooogvvgbvgogorrggbgogobgboooogrvovbvoooggvvrgobroogovvrgoggvrgoooogroovogrbvgoobggggobgvgovgvovbvgorgobgvrggbgboggooorvvoobobvggbgogorbvvrvovgggrg")
count = 0

value = {
    "r": 0,
    "o": 0,
    "y": 0,
    "g": 0,
    "b": 0,
    "v": 0
}

for c in code:
    value[c] = value[c] + 1
    
def replaceCode(code):
    codeTwo = ""
    prevCommand = "r"
    while not (value["r"] == 0 and value["o"] == 0 and value["y"] == 0 and value["g"] == 0 and value["b"] == 0 and value["v"] == 0):
        b = True
        j = waypoint.index(prevCommand)
        while b:
            k = waypoint[j]
            if value[k] > 0:
                codeTwo += k
                prevCommand = k
                value[k] -=1
                b = False
            else:
                if j <= 0:
                    j = 5
                else:
                    j-=1
            if value["r"] == 0 and value["o"] == 0 and value["y"] == 0 and value["g"] == 0 and value["b"] == 0 and value["v"] == 0:
                b = False
    return codeTwo

def findNext(value):
    pos = (count%6)
    steps = 0
    if waypoint[pos] == value:
        steps+=1
        if pos == 5:
            pos = 0
        else:
            pos+=1
    while waypoint[pos] != value:
        if pos == 5:
            pos = 0
        else:
            pos+=1
        steps+=1
    return steps

print(value)
code2 = replaceCode(code)
print(value)
print(code2)
for c in code2: #code2 tu code ändern für Aufgabenteil I
        count = count + findNext(c)
print(count)