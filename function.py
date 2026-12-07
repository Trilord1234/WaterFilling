import state as st

def initbox(height, length):
    st.box = [[0 for _ in range(length)] for _ in range(height)]

def addwalls(x,y):
    st.box[x,y] = 1

def addcolumn(y, height):
    for i in range(1,min(len(st.box), height)+1):
        st.box[-i][y] = 1

def addslab(x):
    x = x+1
    for i in range(len(st.box[-x])):
        st.box[-x][i] = 1
