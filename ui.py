import state as st

uibox = {
    0 : "⬜", #empty
    1 : "⬛", #wall
    2 : "🟦", #water
}

def printbox ():
    for i in range(len(st.box)) :
        for y in range(len(st.box[i])):
            print(uibox[st.box[i][y]],end="")
        print("")
        
def wait():
    input("🌸...")