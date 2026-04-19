
colors = [1,8,3,8,3]
for i in range(len(colors)):
    for j in (i+1,len(colors)):
        if colors[i] != colors[j]:
            temp = colors[j] -colors[i]
            max =max(temp,max)
            return max