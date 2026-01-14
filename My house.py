from tkinter import *
from PIL import Image,ImageTk
window=Tk()

def hummara_ghar():

    root= Toplevel()
    root.title(meri_value.get())

    canvas = Canvas(root, width=500, height=500, bg="lightblue")
    canvas.pack()
    canvas.create_rectangle(200,200,450,450,width=3,fill='blue',outline='brown')

    canvas.create_rectangle(50,200,200,450,width=3,fill='yellow',outline='brown')

    canvas.create_line(120,90,50,200,fill='green',width=3)

    canvas.create_line(120,90,200,200,fill='red',width=3)

    canvas.create_line(380,90,450,200,fill='goldenrod',width=3)
    canvas.create_line(120,90,380,90,fill='brown',width=3)


    file="C:\\Users\\fc\\Pictures\\Camera Roll\\data\\All Gui tkinter course\\Your_House\\image\\download__1_-removebg-preview.png"   
    fil=Image.open(file)
    ImageResized=fil.resize((150,150),Image.Resampling.LANCZOS)
    root.img=ImageTk.PhotoImage(ImageResized)
    canvas.create_image(320,320,image=root.img)


    canvas.create_arc(70,250,180,650,start=0,extent=180,fill='goldenrod',width=4,outline='saddlebrown')

    canvas.create_oval(130,340,150,360,fill='saddlebrown',outline='black',width=4)

    canvas.create_polygon(120,90,380,90,450,200,200,200,fill='peru',outline='saddlebrown',width=4)

    canvas.create_polygon(50, 200,   # Pehla point (ulta hath niche)
                        120,90,    # Doosra point (beech upar)
                        200, 200, fill='sienna',outline='saddlebrown',width=4)

    root.mainloop()

canvas = Canvas(window, width=400, height=300, bg="lightgray")
canvas.pack()



mera_button = Button(window, text="Click here to see house!", bg="green", fg="white",command=hummara_ghar)
canvas.create_window(200, 100, window=mera_button)
                     
# =====================================


meri_value=StringVar()

meri_entry = Entry(window, width=20,textvariable=meri_value)
canvas.create_window(200, 150, window=meri_entry)


mera_label = Label(window, text="enter your house name here👆", bg="yellow")
canvas.create_window(200, 200, window=mera_label)


window.mainloop()