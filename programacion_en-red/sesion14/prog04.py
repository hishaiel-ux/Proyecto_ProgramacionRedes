import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.App()

header = ttk.Frame(app, padding=80, bootstyle="secondary")
header.pack(fill=X)
ttk.Label(header, text="Dashboard", bootstyle="@secondary").pack()
ttk.Label(header, text="Subtitulo").pack()

content = ttk.Frame(app, padding=40)
content.pack(fill=BOTH, expand=YES)
ttk.Label(content, text="Body goes here").pack()

ttk.Button(content, text="Ok").pack()

app.mainloop()