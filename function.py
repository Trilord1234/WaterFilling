import state as st

def initbox(height, length):
    st.box = [[0 for _ in range(length)] for _ in range(height)]

def addwall(y,x):
    st.box[-(y)][x-1] = 1

def addcolumn(y, height):
    for i in range(1,min(len(st.box), height)+1):
        st.box[-i][y-1] = 1

def addslab(x):
    for i in range(len(st.box[-x])):
        st.box[-x][i] = 1

def canbefill():
    rows = len(st.box)
    if rows == 0:
        return []
    cols = len(st.box[0])

    filled = []
    visited = []
    queue = []

    for x in range(cols):
        if st.box[0][x] != 1:
            pos = (0, x)
            visited.append(pos)
            filled.append(pos)
            queue.append(pos)

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while len(queue) > 0:
        y, x = queue.pop(0)
        for dy, dx in directions:
            ny, nx = y + dy, x + dx
            if 0 <= ny < rows and 0 <= nx < cols:
                if (ny, nx) not in visited and st.box[ny][nx] != 1:
                    visited.append((ny, nx))
                    filled.append((ny, nx))
                    queue.append((ny, nx))

    return filled

def fillwater():
    filled = canbefill()
    for y in range(1,len(st.box)+1):
        if y == 1 :
            continue
        wall = False
        maybefill = []
        for x in range(len(st.box[-y])):
            cell = st.box[-y][x]
            undercell = st.box[-y+1][x]
            if cell == 1 and not wall:
                wall = True
            elif wall and cell == 0:
               ny = len(st.box)-y
               if (ny, x) in filled:
                    maybefill.append((-y,x))
            elif wall and cell == 1 :
                if undercell in (1, 2):
                    for row, coll in maybefill:
                        st.box[row][coll] = 2
                maybefill = []