import tkinter as tk
from tkinter import ttk
from PIL import ImageTk, Image 

#=================help function to draw============================
def create_rounded_rect(canvas, x1, y1, x2, y2, radius=25, **kwargs):
    points = [
        # Top edge, left to right
        x1 + radius, y1,   x1 + radius, y1,
        x2 - radius, y1,   x2 - radius, y1,
        x2, y1,            x2, y1 + radius,
        # Right edge, top to bottom
        x2, y1 + radius,   x2, y2 - radius,
        x2, y2 - radius,   x2, y2,
        # Bottom edge, right to left
        x2 - radius, y2,   x2 - radius, y2,
        x1 + radius, y2,   x1 + radius, y2,
        x1, y2,            x1, y2 - radius,
        # Left edge, bottom to top
        x1, y2 - radius,   x1, y1 + radius,
        x1, y1 + radius,   x1, y1
    ]
    # Create the polygon with smoothing enabled
    return canvas.create_polygon(points, **kwargs, smooth=True)

#===================== the root properities ========================================
root = tk.Tk()
root.title("O&X game")
root.geometry("450x640+500+100")
root.attributes("-transparentcolor","#244C2E")

#======================= images that used in the game ======================
pic_logo = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\log for the game.jpg")
back_ground_pic = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\another_background3.jpg")
newgame_pic = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\new_game_button2.jpg")
rest_pic = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\exit_button.jpg")

#======================= editing the images and add it to fite in tk() ======================
res = back_ground_pic.resize((450,640))
res_newgameButton = newgame_pic.resize((165, 115))#165,115
res_reset = rest_pic.resize((70, 30))
newGame_button_pic = ImageTk.PhotoImage(res_newgameButton)
reset_button_pic = ImageTk.PhotoImage(res_reset)
pic_background = ImageTk.PhotoImage(res)
icon =  ImageTk.PhotoImage(pic_logo)
root.iconphoto(True, icon)

#                       canvas and it's widgites 
cava = tk.Canvas(root, width=450, height=640, bg="#603A3A")

#=======================the background pic===========================
background_id = cava.create_image(225, 320,image = pic_background)

#====================== the lines in the X axi==========================
line1XId = cava.create_line(20, 255, 421, 255, width=10, capstyle="round", fill="#030341")
line2XId = cava.create_line(20, 405, 421, 405, width=10, capstyle="round", fill="#030341")

#====================== the lines in the Y axi==========================
line1YId = cava.create_line(150, 113, 150, 554, width=9, capstyle="round", fill="#030341")
line1YId = cava.create_line(287, 113, 287, 554, width=9, capstyle="round", fill="#030341")

#====================== the rectancle in the colum 0 ==========================
rounded_rect_row0_colum0 = create_rounded_rect(cava, 20, 110, 147, 250, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row2_colum0 = create_rounded_rect(cava, 20, 260, 147, 400, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row3_colum0 = create_rounded_rect(cava, 20, 410, 147, 550, radius=35, fill="white", width=2, tags="shape")

#====================== the rectancle in the colum 1 ==========================a
rounded_rect_row0_colum1 = create_rounded_rect(cava, 155, 110, 284, 250, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row1_colum1 = create_rounded_rect(cava, 155, 260, 284, 400, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row2_colum1 = create_rounded_rect(cava, 155, 410, 284, 550, radius=35, fill="white", width=2, tags="shape")

#====================== the rectancle in the colum 2 ==========================
rounded_rect_row0_colum2 = create_rounded_rect(cava, 292, 110, 419, 250, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row1_colum2 = create_rounded_rect(cava, 292, 260, 419, 400, radius=35, fill="white", width=2, tags="shape")
rounded_rect_row2_colum2 = create_rounded_rect(cava, 292, 410, 419, 550, radius=35, fill="white", width=2, tags="shape")

#================================ frame for labals =====================
fram_labals = tk.Frame(cava, width=400, height=40, relief="flat", border=0, background="#244C2E")
fram_labals_id = cava.create_window(220, 60, window=fram_labals)

#******************************** labals **********************

#================================ turn's labal =====================
turn_laba = tk.Label(fram_labals, text="Player X's turn", font=("Arial",12,"bold"), relief="flat",
                    background="#161616",padx=4, foreground="#FEFEFE")
turn_laba.place(x=10, y=8)

#================================  scores labals =====================
xScore_Laba = tk.Label(fram_labals, text="X 0",font=("Arial",14,"bold"), relief="groove",
                    background="#A60808",padx=4, foreground=
                    "#221203")
xScore_Laba.place(x= 200, y=8)

oScore_Laba = tk.Label(fram_labals, text="O 0",font=("Arial",14,"bold"), relief="groove",
                    background="#C8C818",padx=4, foreground=
                    "#060695")
oScore_Laba.place(x=300, y=8)

#==================animation create============================

#================== function for get the location of the tringle =======================
def location(canvas_tringel):
    coordinates = cava.coords(canvas_tringel)

    x1 = coordinates[0] - 35
    y1 = coordinates[1]
    x2 = coordinates[4] + 35
    y2 = coordinates[15] + 35
    return x1, y1, x2, y2

#================== function for draw x animation =======================
def draw_X(canvas_tringel):
    x1, y1, x2, y2 = location(canvas_tringel)  
    x1 += 10
    y1 += 10 
    y2 -=25
                       # 20      110           147     250
    line_one = cava.create_line( x1, y1, x1, y1, fill="blue", width=6, tags="XandO")
    line_two = cava.create_line( x1, y2, x1, y2, fill="blue", width=6, tags="XandO")
    def animation(step = 0):
        x = x1 + step
        y = y1 + step 
        
        yI = y2 - step
        if(x >= x2 - 10 or y >= y2):
            return
        if( yI <= y1):
            return
        cava.coords(line_one, x1, y1, x, y)
        cava.coords(line_two, x1 , y2 , x, yI)
        root.after(30, animation, step + 5)
    animation()
#================== function for draw x animation =======================
def draw_O(canvas_tringel):
    x1, y1, x2, y2 = location(canvas_tringel)
    x1 += 10
    y1 += 10
    circle = cava.create_oval(x1, y1, x1, y2, outline="red", width=6, tags="XandO")

    def animation(steps = 0):
        Ox = x1 + steps
        Oy = y1 + steps
        if (Ox > x2 - 10 or Oy > y2 - 10):
            return
        cava.coords(circle, x1, y1, Ox, Oy)

        root.after(30, animation,steps + 5)
    animation()


flage = False
item_flags = {}
O_score = 0
X_score = 0

#=================== function for select o or x to draw and which rect to draw in=========================
def click_enable():
    global flage
    global item_flags
    item = cava.find_withtag("current")[0]
    if(item in item_flags.keys()):
        return
    item_flags.update({item:flage})
    if(flage):
        draw_O(item)
    else:
        draw_X(item)
    change_turn()
    turn()
    check_winer()
#===============function to determend which turen ======================
def turn():
    global flage
    if (flage):
        flage = False
    else:
        flage = True
#=================== bind the clike with current shape ======================
cava.tag_bind("shape","<Button-1>",lambda e : click_enable() )

#================= check winer========================
def check_winer():
    global O_score
    global X_score
    global item_flags
    try:
            if(probilites()[0]):
                if(probilites()[1]):
                    Top =tk.Toplevel(root,width=200, height=200)
                    la = tk.Label(Top, text="congratolation , o is the winer", font=("Arial",33))
                    la.pack()
                    O_score +=1
                    oScore_Laba.config(text=f"O {O_score}")

                elif (probilites()[2]):
                    Top =tk.Toplevel(root,width=200, height=200)
                    la = tk.Label(Top, text="congratolation , X is the winer", font=("Arial",33))
                    la.pack()
                    X_score +=1
                    xScore_Laba.config(text=f"X {X_score}")
                elif (probilites()[3]):
                    Top =tk.Toplevel(root,width=200, height=200)
                    la = tk.Label(Top, text="tie , no winer", font=("Arial",33))
                    la.pack()
                    root.after(5000, clean_nit)

    except Exception as erro :
        
        print(f"the error {erro}")

#=============================== probilites for winer==========================
def probilites():
    global item_flags
    full_occupation = (6 in item_flags.keys() and 7 in item_flags.keys() and 8 in item_flags.keys()
               and 9 in item_flags.keys() and 10 in item_flags.keys() and 11 in item_flags.keys()
               and 12 in item_flags.keys() and 13 in item_flags.keys() and 14 in item_flags.keys()
               and 6 in item_flags.keys() and 9 in item_flags.keys() and 12 in item_flags.keys()
               and 7 in item_flags.keys() and 10 in item_flags.keys() and 13 in item_flags.keys()
               and 8 in item_flags.keys() and 11 in item_flags.keys() and 14 in item_flags.keys()
               and 6 in item_flags.keys() and 10 in item_flags.keys() and 14 in item_flags.keys()
               and 12 in item_flags.keys() and 10 in item_flags.keys() and 8 in item_flags.keys())

    is_occupation = (6 in item_flags.keys() and 7 in item_flags.keys() and 8 in item_flags.keys()
               or 9 in item_flags.keys() and 10 in item_flags.keys() and 11 in item_flags.keys()
               or 12 in item_flags.keys() and 13 in item_flags.keys() and 14 in item_flags.keys()
               or 6 in item_flags.keys() and 9 in item_flags.keys() and 12 in item_flags.keys()
               or 7 in item_flags.keys() and 10 in item_flags.keys() and 13 in item_flags.keys()
               or 8 in item_flags.keys() and 11 in item_flags.keys() and 14 in item_flags.keys()
               or 6 in item_flags.keys() and 10 in item_flags.keys() and 14 in item_flags.keys()
               or 12 in item_flags.keys() and 10 in item_flags.keys() and 8 in item_flags.keys())
    is_true = (item_flags.get(6) and item_flags.get(7) and item_flags.get(8)
                   or item_flags.get(9) and item_flags.get(10) and item_flags.get(11)
                   or item_flags.get(12) and item_flags.get(13) and item_flags.get(14)
                   or item_flags.get(6) and item_flags.get(9) and item_flags.get(12)
                   or item_flags.get(7) and item_flags.get(10) and item_flags.get(13)
                   or item_flags.get(8) and item_flags.get(11) and item_flags.get(14)
                   or item_flags.get(6) and item_flags.get(10) and item_flags.get(14)
                   or item_flags.get(12) and item_flags.get(10) and item_flags.get(8))
    is_false = (item_flags.get(6) == item_flags.get(7) == item_flags.get(8) == False
                   or item_flags.get(9) == item_flags.get(10) == item_flags.get(11) == False
                   or item_flags.get(12) == item_flags.get(13) == item_flags.get(14) == False
                   or item_flags.get(6) == item_flags.get(9) == item_flags.get(12) == False
                   or item_flags.get(7) == item_flags.get(10) == item_flags.get(13) == False
                   or item_flags.get(8) == item_flags.get(11) == item_flags.get(14) == False
                   or item_flags.get(6) == item_flags.get(10) == item_flags.get(14) == False
                   or item_flags.get(12) == item_flags.get(10) == item_flags.get(8) == False)
    return is_occupation , is_true, is_false,full_occupation
    
#=========================== labal text changes=================
def change_turn():
    if(flage):
        turn_laba.config(text="Player X's turn")
    else:
        turn_laba.config(text="Player O's turn")

# =========================== button to start new game==========
# ============================= function to clean the nit ==============
def clean_nit():
    global item_flags
    item_flags.clear()
    cava.delete("XandO")


#================================  buttons =====================

#================================  new game button =====================
newGame_button = tk.Button(cava, image=newGame_button_pic,command=clean_nit, width=157, height=25,border=0)
newGame_button_id = cava.create_window(110, 590, window = newGame_button)

#================================  exit game button =====================
rest_button = tk.Button(cava, image=reset_button_pic, width=70, height=30,border=0, command=lambda :root.quit())
rest_button_id = cava.create_window(350, 590, window = rest_button)

cava.pack()

root.mainloop()
