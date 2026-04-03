# p227_starter_one_button_shell.py
# Note this will not run in the code editor and must be downloaded

import subprocess
import tkinter as tk
import tkinter.scrolledtext as tksc
from tkinter import filedialog
from tkinter.filedialog import asksaveasfilename


# Modify the do_command function:
# to use the new button as needed
def do_command(command):
    # 1. Declare all globals at the very top
    global command_textbox, url_entry
    
    # 2. Get your values BEFORE you use them in the subprocess
    url_val = url_entry.get()
    if len(url_val) == 0:
        url_val = "::1"

    # 3. UI Updates
    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, f"{command} working on {url_val}....\n")
    command_textbox.update()

    # 4. Run the subprocess
    # Note: Using a list for arguments is safer than string concatenation
    full_cmd = f"{command} {url_val}"
    with subprocess.Popen(full_cmd, shell=True, stdout=subprocess.PIPE, bufsize=1, universal_newlines=True) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END, line)
            command_textbox.update()


# SAVE FUNCTION
def mSave():
  filename = asksaveasfilename(defaultextension='.txt',filetypes = (('Text files', '*.txt'),('Python files', '*.py *.pyw'),('All files', '*.*')))
  if filename is None:
    return
  file = open (filename, mode = 'w')
  text_to_save = command_textbox.get("1.0", tk.END)
  
  file.write(text_to_save)
  file.close()

# FRAME SETUP
root = tk.Tk()
frame = tk.Frame(root)
frame.pack()

# SCREEN SIZE
root.geometry("800x600")
root.resizable(False, False)

# CREATES FRAME
frame_URL = tk.Frame(root, pady=10,  bg="lightblue") # change frame color
frame_URL.pack(side=tk.TOP, fill=tk.X)

# ENTER WEBSITE LABEL
url_label = tk.Label(frame_URL, text="Enter Website URL: ", 
    compound="center",
    font=("Times New Roman", 14),
    bd=0, 
    relief=tk.FLAT, 
    cursor="heart",
    fg="black",
    bg="lightblue")
url_label.pack(side=tk.TOP, padx=(10, 0), pady=(10,0)) # 10px padding on the left side only
url_entry= tk.Entry(frame_URL,  font=("Times New Roman", 14), bg="white") # change font
url_entry.pack(side=tk.TOP, padx=10)


# OUTPUT BOX FRAME
# Use fill=tk.BOTH and expand=True so the text box frame grows correctly
frame_output = tk.Frame(root, bg="lightblue") 
frame_output.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

# OUTPUT BOX
command_textbox = tksc.ScrolledText(frame_output, height=30, width=50)
command_textbox.pack(side=tk.RIGHT, padx=10, pady=10)

# BUTTONS FRAME
# Reduced width to 350 so it doesn't push the text box off screen
frame_buttons = tk.Frame(root, bg="lightblue", width=350, height=600) 
frame_buttons.pack_propagate(False) 
frame_buttons.pack(side=tk.LEFT, fill=tk.Y) # fill=tk.Y fills the height

# BUTTONS
# Reducing pady to (0, 5) for tighter spacing
ping_btn = tk.Button(frame_buttons, text="Check to see if a URL is up and active", 
    command=lambda:do_command("ping"),
    font=("comic sans", 12),
    bd=0, relief="flat", cursor="heart",
    bg="azure", activebackground="gray")
ping_btn.pack(side=tk.TOP, pady=(0, 5), expand=True) 

nslookup_btn = tk.Button(frame_buttons, text="Find the IP Address",
    command=lambda:do_command("nslookup"),
    font=("comic sans", 12),
    bd=0, relief="flat", cursor="heart",
    bg="azure", activebackground="gray")
nslookup_btn.pack(side=tk.TOP, pady=(0, 5), expand=True) 

tracert_btn = tk.Button(frame_buttons, text="Map the path of Data Packets",
    command=lambda:do_command("tracert"),
    font=("comic sans", 12),
    bd=0, relief="flat", cursor="heart",
    bg="azure", activebackground="gray")
tracert_btn.pack(side=tk.TOP, pady=(0, 5), expand=True) 

# SAVE BUTTON
mSave_btn = tk.Button(frame_buttons, text="Save Results", command=mSave)
# pady=(5, 0) + previous button's 5px = 10px total gap
mSave_btn.pack(side=tk.TOP, pady=(5, 0), expand=True)

root.mainloop()
