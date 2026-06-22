import tkinter as tk

from home_page import HomePage


def main():

    root = tk.Tk()

    HomePage(
        root
    )

    root.mainloop()



if __name__ == "__main__":

    main()