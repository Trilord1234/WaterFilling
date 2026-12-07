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
    for y in range(1,len(st.box)+1):
        wall = False
        maybefill = []
        for x in range(len(st.box[-y])):
            cell = st.box[-y][x]
            undercell = st.box[-y+1][x]
            if cell == 1 and not wall:
                wall = True
            elif wall and cell == 0:
               maybefill.append((-y,x))
            elif wall and cell == 1 and undercell in (1, 2):
                for row, coll in maybefill:
                    st.box[row][coll] = 2
                maybefill = []