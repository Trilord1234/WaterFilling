import state as st

def initbox(height, length):
    st.box = [[0 for _ in range(length)] for _ in range(height)]

def addwall(y,x):
    st.box[-(y)][x-1] = 1

def addcolumn(y, height):
    for i in range(1,min(len(st.box), height)+1):
        st.box[-i][y-1] = 1

def addslab(x):
    x = x+1
    for i in range(len(st.box[-x])):
        st.box[-x][i] = 1

def fillwater():
    maybefill=[]
    wall=False
    for y in range(1,len(st.box)):
        for x in range(len(st.box[-y])):
            if st.box[y][x] == 1 and wall==False:
                wall = True
            elif wall == True and st.box[y][x] == 0:
               maybefill.append((y,x))
            elif wall == True and st.box[y][x] == 1:
                for i in range(len(maybefill)):
                    coordy, coordx = maybefill[i]
                    st.box[coordy][coordx] = 2
                maybefill = []
        wall = False
        maybefill = []