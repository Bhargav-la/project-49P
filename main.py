import tkinter as tk, random, string

def gen():
    r.set(''.join(random.choice(string.ascii_letters+string.digits+string.punctuation)
                  for _ in range(int(e.get()))))

root = tk.Tk()
e = tk.Entry(root); e.pack()
tk.Button(root, text="Generate", command=gen).pack()
r = tk.StringVar()
tk.Entry(root, textvariable=r, width=25).pack()
root.mainloop()
