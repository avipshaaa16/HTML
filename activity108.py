from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

#----------------------------------
#setting up main window
#---------------------------------
root = Tk()
root.title("Denomination Counter")
root.configure(bg="lightblue")
root.geometry("650x400")

#---------------------------------
#adding image and labels in main window
#---------------------------------
upload = Image.open("app_img.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg="lightblue")
label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome To Denomination Counter Application",
    bg="light blue"
)
label1.place(relx=0.5, y=340, anchor=CENTER)

#---------------------------------
#function to open messagebox
#---------------------------------
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )
    if MsgBox == "ok":
        topwin()

#---------------------------------
#adding button in main window
#---------------------------------
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white"
)
button1.place(x=260, y=360)

#---------------------------------
#function to open new window
#---------------------------------
def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter the total amount", bg="light grey")
    entry = Entry(top)

    lbl = Label(
        top,
        text="Here are the number of notes for each denomination",
        bg="light grey"
    )

    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    #---------------------------------
    # calculation function 
    #---------------------------------   
    def calculator():
        