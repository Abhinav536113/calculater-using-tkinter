import tkinter as tk
def clear():
    num1.delete(0,tk.END)
    num2.delete(0,tk.END)
    result.config(text='result:')
def divide():
    result.config(text=f'result{int(num1.get())/int(num2.get())}')
def multiply():
    result.config(text=f'result:{int(num1.get())*int(num2.get())}')
def subtract():
    result.config(text=f'result:{int(num1.get())-int(num2.get())}')
def add():
    result.config(text=f'result:{int(num1.get())+int(num2.get())}')
root=tk.Tk()
root.title('calculater')
root.geometry('400x400')
root.config(bg='green')
tk.Label(root,text='enter the first number').grid(row=0,column=0)
tk.Label(root,text='enter the second number').grid(row=1,column=0)
num1=tk.Entry(root)
num2=tk.Entry(root)
num1.grid(row=0,column=1)
num2.grid(row=1,column=1)
tk.Button(root,text='+',command=add).grid(row=2,column=0,columnspan=2)
tk.Button(root,text='-',command=subtract).grid(row=2, column=1)
tk.Button(root,text='x',command=multiply).grid(row=2, column=2)
tk.Button(root,text='/',command=divide).grid(row=2, column=3)
tk.Button(root,text='ac',command=clear).grid(row=2, column=4)
result=tk.Label(root,text='result:')
result.grid(row=3, column=0, columnspan=2)
root.mainloop()