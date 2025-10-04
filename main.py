from tkinter import *
from src.views.calculator_factories import root_views, Calculator_line, make_buttons

def main():
    root = Tk()
    entry = Entry()
    label = Label()
    



    root_views(root)
    Calculator_line(root, label, entry)
    make_buttons(root)


    mainloop()








if __name__ == '__main__':
    main()
