# I know it's not professional to put all the code in just one file , but this is the way i find it to do it :)




from tkinter import *

# create and customise the root
def root_views(root) -> None:

    root.title('Calculator')
    root.resizable(0, 0)
    root.config(bg='black')

# create and customise the calculator line that's includ the label, the entry and adds the function add_to_calculator line
def Calculator_line(root, label, entry) -> None:

    global calculator_lines
    calculator_lines = StringVar()
    


    label = Label(root,  text=calculator_lines , pady=10, border=3, )
    label.grid(row=0, column=0, columnspan=5)
   
    
    entry = Entry(
        root,textvariable=calculator_lines,
          bg='black', fg='orange', font=('Arial', 14, 'bold'), border=3 )





    entry.grid(row=0, column=0, columnspan=5, sticky='news' )

    


    global add_to_calculator_line
    def add_to_calculator_line(button_number ):

        global calculator_lines
        calculator_lines.set(calculator_lines.get() + button_number)

# get all the numbers and the mathematical functions and calculate it with eval function
def sum() -> None:

    try:
        global calculator_lines
        calculator_lines.set(eval(str(calculator_lines.get())))
        if calculator_lines.get() == '':
            calculator_lines.set('Nothing to calculate')

    except:
        if calculator_lines.get() == '':
            calculator_lines.set('Nothing to calculate')

        else:    
            calculator_lines.set('Error')
        
# clear the calculator line        
def clear() -> None: 

    global calculator_lines
    calculator_lines.set('')

# make and customise all the buttons
def make_buttons(root) -> None:

    
    button_1 = Button(
        root, text='1', command=lambda:add_to_calculator_line('1')
          ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
          activebackground='orange', activeforeground='black'
        )

    button_2 = Button(
        root, text='2', command=lambda:add_to_calculator_line('2')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_3 = Button(
        root, text='3', command=lambda:add_to_calculator_line('3')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_4 = Button(
        root, text='4', command=lambda:add_to_calculator_line('4')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_5 = Button(
        root, text='5', command=lambda:add_to_calculator_line('5')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_6 = Button(
        root, text='6', command=lambda:add_to_calculator_line('6')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_7 = Button(
        root, text='7', command=lambda:add_to_calculator_line('7')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_8 = Button(
        root, text='8', command=lambda:add_to_calculator_line('8')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )

    button_9 = Button(
        root, text='9', command=lambda:add_to_calculator_line('9')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
                       )

    button_0 = Button(
        root, text='0', command=lambda:add_to_calculator_line('0')
        ,padx=30, pady=10, bg='black', fg='orange', relief='sunken', font=('Arial', 12, 'bold'),
        activebackground='orange', activeforeground='black'
        )


    
    button_1.grid(row=3 , column=1)
    button_2.grid(row=3 , column=2)
    button_3.grid(row=3 , column=3)
    button_4.grid(row=2 , column=1)
    button_5.grid(row=2 , column=2)
    button_6.grid(row=2 , column=3)
    button_7.grid(row=1 , column=1)
    button_8.grid(row=1 , column=2)
    button_9.grid(row=1 , column=3)
    button_0.grid(row=4 , column=2)



    add_button = Button(
        root, text='+', command=lambda: add_to_calculator_line('+'),
        padx=40, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
        )

    subtract_button = Button(
        root, text='- ', command=lambda: add_to_calculator_line('-'),
        padx=40, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                              )

    multiple_button = Button(
        root, text='x', command=lambda: add_to_calculator_line('*'),
        padx=40, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                              )

    division_button = Button(
        root, text='%', command=lambda: add_to_calculator_line('/'),
        padx=40, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                              )


    equal_button = Button(
        root, text='=', command=sum,
        pady=10, bg='orange' , relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                           )
    
    clear_button = Button(
        root, text='C', command=clear,
        padx=30, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                           )
    
    dot_button = Button(
        root, text='. ', command=lambda: add_to_calculator_line('.'),
        padx=30, pady=10, bg='orange', relief='raised', font=('Arial', 12, 'bold'),
        activebackground='black', activeforeground='orange'
                         )







    add_button.grid(row=1, column=4)
    subtract_button.grid(row=2, column=4)
    multiple_button.grid(row=3, column=4)
    division_button.grid(row=4, column=4)
    equal_button.grid(row=5, column=0, columnspan=5, sticky='news')
    clear_button.grid(row=4, column=1)
    dot_button.grid(row=4, column=3)
    
