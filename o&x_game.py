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

#======================= images that used in the game ======================
pic_logo = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\log for the game.jpg")
back_ground_pic = Image.open(r"C:\my life1\python\challenges\X&O game\imags\ui and ux\another_background2_withoutediting.jpg")

#======================= editing the images and add it to fite in tk() ======================
res = back_ground_pic.resize((450,640))
pic_background = ImageTk.PhotoImage(res)
icon =  ImageTk.PhotoImage(pic_logo)
root.iconphoto(True, icon)

#                       canvas and it's widgites 
cava = tk.Canvas(root, width=450, height=640, bg="#603A3A")

#=======================the background pic===========================
background_id = cava.create_image(225, 320,image = pic_background)

#====================== the lines in the X axi==========================
line1XId = cava.create_line(20, 255, 421, 255, width=10, capstyle="round", fill="#025109")
line2XId = cava.create_line(20, 405, 421, 405, width=10, capstyle="round", fill="#025109")

#====================== the lines in the Y axi==========================
line1YId = cava.create_line(150, 113, 150, 554, width=9, capstyle="round", fill="#025109")
line1YId = cava.create_line(287, 113, 287, 554, width=9, capstyle="round", fill="#025109")

#====================== the rectancle in the colum 0 ==========================
rounded_rect_row0_colum0 = create_rounded_rect(cava, 20, 110, 147, 250, radius=35, fill="white", width=2)
rounded_rect_row2_colum0 = create_rounded_rect(cava, 20, 260, 147, 400, radius=35, fill="white", width=2)
rounded_rect_row3_colum0 = create_rounded_rect(cava, 20, 410, 147, 550, radius=35, fill="white", width=2)

#====================== the rectancle in the colum 1 ==========================
rounded_rect_row0_colum1 = create_rounded_rect(cava, 155, 110, 284, 250, radius=35, fill="white", width=2)
rounded_rect_row1_colum1 = create_rounded_rect(cava, 155, 260, 284, 400, radius=35, fill="white", width=2)
rounded_rect_row2_colum1 = create_rounded_rect(cava, 155, 410, 284, 550, radius=35, fill="white", width=2)

#====================== the rectancle in the colum 2 ==========================
rounded_rect_row0_colum2 = create_rounded_rect(cava, 292, 110, 419, 250, radius=35, fill="white", width=2)
rounded_rect_row1_colum2 = create_rounded_rect(cava, 292, 260, 419, 400, radius=35, fill="white", width=2)
rounded_rect_row2_colum2 = create_rounded_rect(cava, 292, 410, 419, 550, radius=35, fill="white", width=2)

#******************************** labals **********************

#================================ turn's labal =====================
turn_laba = tk.Label(cava, text="Player X's turn", font=("Arial",12,"bold"), relief="flat",
                    background="#50BA04",padx=4, foreground="#FEFEFE")
labaOfTurn_id = cava.create_window(90, 50, window = turn_laba)

#================================  scores labals =====================
#================================  scores labals =====================
xScore_Laba = tk.Label(cava, text="X 2",font=("Arial",14,"bold"), relief="groove",
                    background="#50BA04",padx=4, foreground=
                    "#060695")
xScore_Laba_id = cava.create_window(250, 50, window = xScore_Laba)

oScore_Laba = tk.Label(cava, text="O 2",font=("Arial",14,"bold"), relief="groove",
                    background="#50BA04",padx=4, foreground=
                    "#060695")

oScore_Laba_id = cava.create_window(350, 50, window = oScore_Laba)

#================================ buttons =====================
newGameButton = tk.Button()
cava.pack()


root.mainloop()
