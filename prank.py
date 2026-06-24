import tkinter as tk

root = tk.Tk()
root.title("ALERTE")
root.geometry("500x300")
root.configure(bg="black")

label = tk.Label(
root,
text="☠️ ALERTE ☠️\n\n😂 TU T'ES FAIT HACK 😂",
fg="red",
bg="black",
font=("Courier", 16)
)
label.pack(expand=True)

root.mainloop()