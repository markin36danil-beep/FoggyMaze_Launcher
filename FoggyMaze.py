import tkinter as tk
root = tk.Tk()
root.title('FoggyMaze - ИГРА')
root.geometry('400x200')
root.configure(bg='black')
tk.Label(root, text='FoggyMaze запущен!', fg='red', bg='black', font=('Arial', 16)).pack(expand=True)
root.mainloop()
