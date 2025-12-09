import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Treeview Example")
root.geometry("500x300")

# Frame to hold tree + scrollbar
frame = ttk.Frame(root)
frame.pack(fill="both", expand=True)

# Scrollbar
tree_scroll = ttk.Scrollbar(frame)
tree_scroll.pack(side="right", fill="y")

# Create Treeview
tree = ttk.Treeview(
    frame,
    columns=("Name", "Age", "Country"),
    show="headings",
    yscrollcommand=tree_scroll.set
)

tree.pack(fill="both", expand=True)

tree_scroll.config(command=tree.yview)

# Define column headings
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("Country", text="Country")

# Configure column widths
tree.column("Name", width=150)
tree.column("Age", width=80, anchor="center")
tree.column("Country", width=150)

# Add some rows
tree.insert("", "end", values=("Alice", 24, "USA"))
tree.insert("", "end", values=("Bob", 31, "Canada"))
tree.insert("", "end", values=("Charlie", 29, "UK"))
tree.insert("", "end", values=("Diana", 22, "Germany"))

# Add selection listener
def on_row_select(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0], "values")
        print("Selected row:", values)

tree.bind("<<TreeviewSelect>>", on_row_select)

root.mainloop()
