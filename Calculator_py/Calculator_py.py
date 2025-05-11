

from tkinter import*

root = Tk()
root.title('Calculator')
root.geometry('340x320+900+100')
root.resizable(0,0) # بتخلي المستخدم ميعرفش يتحكم ف ابعاد النافذه
root.configure(bg='black')

display_screen=Entry(root,bd=5,bg='white',font='arial 20',justify='right')
display_screen.grid(row=0,column=0,columnspan=5,pady=5,padx=5,sticky='we')

def click(value):
   if value=='=':
       try:
           res = eval(display_screen.get())
           display_screen.delete(0,END)
           display_screen.insert(END,str(res))
       except:
           display_screen.delete(0,END)
           display_screen.insert(END,'Math Error')
           
   elif value=='C':
        display_screen.delete(0,END)
    
   else:
        display_screen.insert(END,value)
        
button=[
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','C','=','+']
    ]

for r ,row in enumerate(button,start=1):
    for c,char in enumerate(row):
        if char=='C':
           btn = Button(root,text=char,font='arial 20',bg='orange',fg='black' ,width=4, height=1, command=lambda val=char: click(val))
           btn.grid(row=r,column=c,padx=5,pady=5)    # 1-  value ال -2  حفظنا ال def click عشان تندهlambdaحطينا
           
        elif char=='+' or char=='-'or char=='*' or char=='/':
            
            btn = Button(root,text=char,font='arial 20',bg='blue',fg='black' ,width=4, height=1, command=lambda val=char: click(val))
            btn.grid(row=r,column=c,padx=5,pady=5)
            
        elif char=='=':  
            btn = Button(root,text=char,font='arial 20',bg='red',fg='black' ,width=4, height=1, command=lambda val=char: click(val))
            btn.grid(row=r,column=c,padx=5,pady=5)
        else:
            btn = Button(root,text=char,font='arial 20',bg='lightblue',fg='black' ,width=4, height=1, command=lambda val=char: click(val))
            btn.grid(row=r,column=c,padx=5,pady=5)

root.mainloop()
