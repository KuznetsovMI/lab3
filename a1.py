chact = input().split()
x1 = int(chact[0])
y1 = int(chact[1])
x2 = int(chact[2])
y2 = int(chact[3])

mesto = 0
mesto1 = 0
if x1 > 0 and y1 > 0:
    mesto = 1
elif x1 < 0 and y1 > 0:
    mesto = 2
elif x1 < 0 and y1 < 0:
    mesto = 3
else:
    mesto = 4

mesto = 0
if x2 > 0 and y2 > 0:
    mesto1 = 1
elif x2 < 0 and y2 > 0:
    mesto1 = 2
elif x2 < 0 and y2 < 0:
    mesto1 = 3
else:
    mesto1 = 4

if mesto == mesto1:
    if mesto == 1:
        print ('1 четверть')
    elif mesto == 2:
        print ('2 четвереть')
    elif mesto == 3:
        print ('3четрветь ')
    else:
        print ('4 четрветь')
else:
    print ('точки не лежат в одной чеверти')

