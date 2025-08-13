import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import * 
from tkinter import *

root = ttk.Window(themename="pulse")


# root = Tk()

# def testVal(inStr,acttyp):
#     if acttyp == '1': #insert
#         if not inStr.isdigit():
#             return False
#     return True

# entry = Entry(root, validate="key")
# entry['validatecommand'] = (entry.register(testVal),'%P','%d')
# entry.pack()

# root.mainloop()

root.title("                              Simple calculator")
input = ttk.Entry(root,width=21,font=("Arial", 21))
input.grid(row=0,column=0,columnspan=4,padx=1,pady=2)

root.geometry("420x350")

root.resizable(False,False)

def Button_click(input_munber):
    output = input.get()
    output = output + input_munber
    input.delete(0,END)
    input.insert(0,output)

def Button_allClear():
    input.delete(0,END)

def Button_add():
    global operation
    operation = "add"
    global first_number
    first_number = input.get()
    input.delete(0,END)

def Button_minus():
    global operation
    operation = "minus"
    global first_number
    first_number = input.get()
    input.delete(0,END)

def Button_multiply():
    global operation
    operation = "multiply"
    global first_number
    first_number = input.get()
    input.delete(0,END)

def Button_divide():
    global operation
    operation = "divide"
    global first_number
    first_number = input.get()
    input.delete(0,END)

def Button_modulus():
    global operation
    operation = "modulus"
    global first_number
    first_number = input.get()
    input.delete(0,END)

def dot_click():
    output = input.get()
    if '.' not in output:
        new_input = output + '.'
        input.delete(0, END)
        input.insert(0, new_input)    

def result():
    second_number = input.get()
    if '.' in second_number or first_number:
        if operation == 'add':
            result = float(first_number) + float(second_number)
        elif operation == 'minus':
            result = float(first_number) - float(second_number)
        elif operation == 'multiply':
            result = float(first_number) * float(second_number)
        elif operation == 'divide':
            if second_number==0:
                x="Second number can not be zero"
                input.delete(0,END)
                input.insert(0,x)
            else:
                result = float(first_number) / float(second_number)
        elif operation == 'modulus':
            result = float(first_number) % float(second_number)
    else:
        if operation == 'add':
            result = int(first_number) + int(second_number)
        elif operation == 'minus':
            result = int(first_number) - int(second_number)
        elif operation == 'multiply':
            result = int(first_number) * int(second_number)
        elif operation == 'divide':
            if second_number==0:
                x="Second number can not be zero"
                input.delete(0,END)
                input.insert(0,x)
            else:
                result = int(first_number) / int(second_number)
        elif operation == 'modulus':
            result = int(first_number) % int(second_number)        
    
    input.delete(0,END)
    input.insert(0,result)

def exit():
    root.destroy()

def backspace():
    output = input.get()
    output = str(output)[:len(output)-1]
    input.delete(0,END)
    input.insert(0,output)

my_style = ttk.Style()
my_style.configure('dark.Outline.TButton', font=("Helvetica", 20))
my_style.configure('dark.TButton', font=("Helvetica", 20))
my_style.configure('secondary.TButton', font=("Helvetica", 20))

Button_dot =ttk.Button(root,width=4,text=".",command=dot_click,style='secondary.TButton')
Button_0 = ttk.Button(root,width=4,text="0",command=lambda:Button_click("0"),style='dark.Outline.TButton')
Button_equalto = ttk.Button(root,width=4,text="=",command=result,bootstyle=DARK,style='dark.TButton')
Button_multiply=ttk.Button(root,width=4,text="x",command=Button_multiply,style='secondary.TButton')

Button_1 = ttk.Button(root,width=4,text="1",command=lambda:Button_click('1'),style='dark.Outline.TButton')
Button_2 = ttk.Button(root,width=4,text="2",command=lambda:Button_click('2'),style='dark.Outline.TButton')
Button_3 = ttk.Button(root,width=4,text="3",command=lambda:Button_click('3'),style='dark.Outline.TButton')
Button_divide = ttk.Button(root,width=4,text="/",command=Button_divide,style='secondary.TButton')

Button_4 = ttk.Button(root,width=4,text="4",command=lambda:Button_click('4'),style='dark.Outline.TButton')
Button_5 = ttk.Button(root,width=4,text="5",command=lambda:Button_click('5'),style='dark.Outline.TButton')
Button_6 = ttk.Button(root,width=4,text="6",command=lambda:Button_click('6'),style='dark.Outline.TButton')
Button_minus = ttk.Button(root,width=4,text="-",command=Button_minus,style='secondary.TButton')

Button_7 = ttk.Button(root,width=4,text="7",command=lambda:Button_click('7'),style='dark.Outline.TButton')
Button_8 = ttk.Button(root,width=4,text="8",command=lambda:Button_click('8'),style='dark.Outline.TButton')
Button_9 = ttk.Button(root,width=4,text="9",command=lambda:Button_click('9'),style='dark.Outline.TButton')
Button_plus = ttk.Button(root,width=4,bootstyle="secondary",text="+",command=Button_add,style='secondary.TButton')

Button_ac = ttk.Button(root,width=4,text="AC",command=Button_allClear,style='secondary.TButton')
Button_modulus= ttk.Button(root,width=4,text="%",command=Button_modulus,style='secondary.TButton')
Button_exit = ttk.Button(root,width=4,text="Exit",command=exit,style='secondary.TButton')
Button_backspace = ttk.Button(root,width=4,text="Del",command=backspace,style='secondary.TButton')

Button_dot.grid(padx=1,pady=2,row=5,column=0)
Button_0.grid(padx=1,pady=2,row=5,column=1)
Button_equalto.grid(padx=1,pady=2,row=5,column=3)
Button_multiply.grid(padx=1,pady=2,row=4,column=3)

Button_1.grid(padx=1,pady=2,row=4,column=0)
Button_2.grid(padx=1,pady=2,row=4,column=1)
Button_3.grid(padx=1,pady=2,row=4,column=2)
Button_divide.grid(padx=1,pady=2,row=3,column=3)

Button_4.grid(padx=1,pady=2,row=3,column=0)
Button_5.grid(padx=1,pady=2,row=3,column=1)
Button_6.grid(padx=1,pady=2,row=3,column=2)
Button_minus.grid(padx=1,pady=2,row=2,column=3)

Button_7.grid(padx=1,pady=2,row=2,column=0)
Button_8.grid(padx=1,pady=2,row=2,column=1)
Button_9.grid(padx=1,pady=2,row=2,column=2)
Button_plus.grid(padx=1,pady=2,row=1,column=3)

Button_ac.grid(padx=1,pady=2,row=1,column=0)
Button_modulus.grid(padx=1,pady=2,row=5,column=2)
Button_exit.grid(padx=1,pady=2,row=1,column=2)
Button_backspace.grid(padx=1,pady=2,row=1,column=1)


root.mainloop()
