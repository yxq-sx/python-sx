import tkinter as tk
import webbrowser

def open_url():
    url = entry.get()
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)

root = tk.Tk()
root.title("简易浏览器")
root.geometry("450x100")

tk.Label(root, text="输入网址：").pack(side="left", padx=5)
entry = tk.Entry(root, width=40)
entry.pack(side="left", padx=5)
btn = tk.Button(root, text="打开", command=open_url)
btn.pack(side="left")

root.mainloop()
