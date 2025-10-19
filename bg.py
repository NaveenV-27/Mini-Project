from tkinter import*
from PIL import ImageTk,Image
app=Tk()
app.title("Welcome")
img=Image.open("image_1.png")
"""bg=ImageTk.PhotoImage(img)
app.geometry("700x450")
label=Label(app,image=bg)
label.place(x=0,y=0)
label2=Label(app,text="Hello kittens",font=("Time New Roman",24))
label2.place(x=50,y=100)"""
app.geometry("700x450")

# Open the Image File
bg = ImageTk.PhotoImage(img)

# Create a Canvas
canvas = Canvas(app, width=700, height=3500)
canvas.pack(fill=BOTH, expand=True)

# Add Image inside the Canvas
canvas.create_image(0, 0, image=bg, anchor='nw')

# Function to resize the window
def resize_image(e):
    global image, resized, image2
   # open image to resize it
    image = Image.open("image_1.png")
   # resize the image with width and height of root
    resized = image.resize((e.width, e.height), Image.ANTIALIAS)
    image2 = ImageTk.PhotoImage(resized)
    canvas.create_image(0, 0, image=image2, anchor='nw')
app.bind("<Configure>", resize_image)
app.mainloop()