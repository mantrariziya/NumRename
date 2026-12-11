# -------------------------------------------------------------------------------
# MantOS NumRename - Rename All Photos In Numbers On One Click
# -------------------------------------------------------------------------------
import os
import uuid
import tkinter as tk

def _apply_mantos_icon(win):
    try:
        import os, sys
        ico_path = ''
        for bd in (
            getattr(sys, '_MEIPASS', ''),
            os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else '',
            os.path.dirname(os.path.abspath(__file__)),
        ):
            if bd:
                cand = os.path.join(bd, 'assets', 'icons', 'my_icon.ico')
                if os.path.isfile(cand):
                    ico_path = cand
                    break
        if not ico_path:
            return
        try:
            if isinstance(win, tk.Tk):
                win.iconbitmap(default=ico_path)
            else:
                win.iconbitmap(ico_path)
        except Exception:
            try:
                win.iconbitmap(ico_path)
            except Exception:
                pass
        try:
            from PIL import Image, ImageTk
            ico = Image.open(ico_path)
            best = ico
            for frame in range(10):
                try:
                    ico.seek(frame)
                    if ico.size[0] > best.size[0]:
                        best = ico.copy()
                except EOFError:
                    break
            p_lg = ImageTk.PhotoImage(best.convert('RGBA').resize((256, 256), Image.LANCZOS))
            p_sm = ImageTk.PhotoImage(best.convert('RGBA').resize((32, 32), Image.LANCZOS))
            win._mantos_icons = (p_lg, p_sm)
            win.wm_iconphoto(isinstance(win, tk.Tk), p_lg, p_sm)
        except Exception:
            pass
    except Exception:
        pass

from tkinter import filedialog, messagebox
import webbrowser

def rename_images():
    folder_path = folder_entry.get().strip()
    start_number = start_number_entry.get().strip()

    if not start_number.isdigit():
        messagebox.showerror("Error", "Please Enter A Valid Number To Start Renaming.")
        return

    start_number = int(start_number)

    if not folder_path:
        messagebox.showerror("Error", "Please Select A Folder.")
        return

    if not os.path.isdir(folder_path):
        messagebox.showerror("Error", "Invalid Folder Path.")
        return

    files = os.listdir(folder_path)
    image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    image_files.sort()

    if not image_files:
        messagebox.showerror("Error", "No Valid Image Files Found In The Selected Folder.")
        return

    # Two-pass rename to prevent collision/overwrite if target numbers already exist
    temp_prefix = f"__temp_ram_{uuid.uuid4().hex[:8]}_"
    temp_list = []

    # Step 1: Rename all target files to unique temporary names
    for index, file in enumerate(image_files):
        extension = os.path.splitext(file)[1]
        temp_name = f"{temp_prefix}{index}{extension}"
        old_path = os.path.join(folder_path, file)
        temp_path = os.path.join(folder_path, temp_name)
        os.rename(old_path, temp_path)
        temp_list.append((temp_path, extension))

    # Step 2: Rename all temporary files to their final sequential names
    for index, (temp_path, extension) in enumerate(temp_list):
        new_name = f"{start_number + index}{extension}"
        final_path = os.path.join(folder_path, new_name)
        os.rename(temp_path, final_path)

    messagebox.showinfo("Operation Completed", "All Images Have Been Renamed Successfully!")

def browse_folder():
    folder_selected = filedialog.askdirectory(title="Select Folder")
    if folder_selected:
        folder_entry.delete(0, tk.END)
        folder_entry.insert(0, folder_selected)

try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

try:
    import ctypes
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("MantOS.NumRename.1.0")
except Exception:
    pass
window = tk.Tk()
_apply_mantos_icon(window)
window.title("MantOS NumRename")
window.configure(bg="#0B1120")
window.resizable(True, True)
window.columnconfigure(0, weight=1)
window.rowconfigure(0, weight=1)

main_card = tk.Frame(window, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=24, pady=20)
main_card.grid(row=0, column=0, sticky="nsew", padx=18, pady=(18, 10))
main_card.columnconfigure(1, weight=1)

hdr = tk.Frame(main_card, bg="#111C33")
hdr.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 14))
hdr.columnconfigure(0, weight=1)
tk.Label(hdr, text="MantOS NumRename", font=("Segoe UI", 16, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
tk.Label(hdr, text="Collision-safe sequential numbered image renamer", font=("Segoe UI", 9), bg="#111C33", fg="#94A3B8", anchor="w").grid(row=1, column=0, sticky="w", pady=(2, 0))
tk.Label(hdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, rowspan=2, sticky="e")

tk.Frame(main_card, bg="#1E293B", height=1).grid(row=1, column=0, columnspan=3, sticky="ew", pady=(0, 14))
tk.Label(main_card, text="Target Folder", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=2, column=0, sticky="w", padx=(0, 12), pady=6)
folder_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
folder_entry.grid(row=2, column=1, sticky="ew", pady=6, ipady=6)
tk.Button(main_card, text="Browse", command=browse_folder, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#E2E8F0", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=14, pady=5, cursor="hand2").grid(row=2, column=2, sticky="e", padx=(10, 0), pady=6)
tk.Label(main_card, text="Start Number", font=("Segoe UI", 10, "bold"), bg="#111C33", fg="#CBD5E1", anchor="w").grid(row=3, column=0, sticky="w", padx=(0, 12), pady=6)
start_number_entry = tk.Entry(main_card, font=("Segoe UI", 11), bg="#0F172A", fg="#F8FAFC", insertbackground="#60A5FA", relief="flat", highlightbackground="#334155", highlightcolor="#3B82F6", highlightthickness=1)
start_number_entry.grid(row=3, column=1, columnspan=2, sticky="ew", pady=6, ipady=6)
start_number_entry.insert(0, "1")
def open_help_window():
    help_win = tk.Toplevel(window)
    _apply_mantos_icon(help_win)
    help_win.title("How to Use - MantOS NumRename")
    help_win.configure(bg="#0B1120")
    help_win.resizable(True, True)
    help_win.columnconfigure(0, weight=1)
    help_win.rowconfigure(0, weight=1)
    help_win.transient(window)
    hcard = tk.Frame(help_win, bg="#111C33", highlightbackground="#1E293B", highlightthickness=1, padx=22, pady=18)
    hcard.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)
    hcard.columnconfigure(0, weight=1)
    hcard.rowconfigure(2, weight=1)
    hhdr = tk.Frame(hcard, bg="#111C33")
    hhdr.grid(row=0, column=0, sticky="ew", pady=(0, 12))
    hhdr.columnconfigure(0, weight=1)
    tk.Label(hhdr, text="How to Use - MantOS NumRename", font=("Segoe UI", 14, "bold"), bg="#111C33", fg="#F8FAFC", anchor="w").grid(row=0, column=0, sticky="w")
    tk.Label(hhdr, text="MantOS", font=("Segoe UI", 9, "bold"), bg="#1E3A8A", fg="#93C5FD", padx=10, pady=3).grid(row=0, column=1, sticky="e")
    tk.Frame(hcard, bg="#1E293B", height=1).grid(row=1, column=0, sticky="ew", pady=(0, 12))
    tframe = tk.Frame(hcard, bg="#0F172A", highlightbackground="#334155", highlightthickness=1)
    tframe.grid(row=2, column=0, sticky="nsew")
    tframe.columnconfigure(0, weight=1)
    tframe.rowconfigure(0, weight=1)
    hsb = tk.Scrollbar(tframe, orient="vertical")
    hsb.grid(row=0, column=1, sticky="ns")
    hbox = tk.Text(tframe, wrap="word", font=("Segoe UI", 10), bg="#0F172A", fg="#E2E8F0", relief="flat", padx=14, pady=12, borderwidth=0, highlightthickness=0, yscrollcommand=hsb.set, height=11, width=54)
    hbox.grid(row=0, column=0, sticky="nsew")
    hsb.config(command=hbox.yview)
    hbox.insert("1.0", 'MantOS NumRename - How to Use\n\n1. Click Browse to select your images folder (.jpg, .jpeg, .png).\n2. Enter a Start Number (for example: 1 or 100).\n3. Click Rename Images.\n\nSafety:\n- Uses a two-pass temporary rename so existing numbered files never overwrite each other.')
    hbox.config(state="disabled")
    tk.Button(hcard, text="Close", command=help_win.destroy, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=20, pady=8, cursor="hand2").grid(row=3, column=0, sticky="ew", pady=(14, 0))
    help_win.update_idletasks()
    _psw = help_win.winfo_screenwidth()
    _psh = help_win.winfo_screenheight()
    _hw = max(500, min(help_win.winfo_reqwidth() + 20, _psw - 80))
    _hh = max(320, min(help_win.winfo_reqheight() + 20, _psh - 80))
    help_win.minsize(440, 280)
    help_win.geometry(f"{_hw}x{_hh}+{(_psw - _hw)//2}+{(_psh - _hh)//2}")

btn_frame = tk.Frame(main_card, bg="#111C33")
btn_frame.grid(row=4, column=0, columnspan=3, sticky="ew", pady=(14, 2))
btn_frame.columnconfigure(0, weight=2)
btn_frame.columnconfigure(1, weight=1)
btn_frame.columnconfigure(2, weight=1)
tk.Button(btn_frame, text="Rename Images", command=rename_images, font=("Segoe UI", 10, "bold"), bg="#2563EB", fg="#FFFFFF", activebackground="#3B82F6", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=0, sticky="ew", padx=(0, 8))
tk.Button(btn_frame, text="Help", command=open_help_window, font=("Segoe UI", 10, "bold"), bg="#1E3A8A", fg="#E2E8F0", activebackground="#2563EB", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=1, sticky="ew", padx=(4, 4))
tk.Button(btn_frame, text="Exit", command=window.quit, font=("Segoe UI", 10, "bold"), bg="#1E293B", fg="#CBD5E1", activebackground="#334155", activeforeground="#FFFFFF", relief="flat", padx=16, pady=9, cursor="hand2").grid(row=0, column=2, sticky="ew", padx=(8, 0))

def open_instagram(event):
    webbrowser.open("https://github.com/mantrariziya")

def open_telegram(event):
    webbrowser.open("https://mantos.in/")

footer_frame = tk.Frame(window, bg="#0B1120")
footer_frame.grid(row=1, column=0, sticky="ew", padx=18, pady=(0, 12))
footer_frame.columnconfigure(0, weight=1)
footer_frame.columnconfigure(1, weight=1)
left_footer = tk.Label(footer_frame, text="© 2026 | A product by MantOS", font=("Segoe UI", 9), fg="#60A5FA", bg="#0B1120", anchor="w", cursor="hand2")
left_footer.grid(row=0, column=0, sticky="w")
left_footer.bind("<Button-1>", open_telegram)
right_footer = tk.Label(footer_frame, text="Developed By - Mantra Riziya", font=("Segoe UI", 9, "bold"), fg="#94A3B8", bg="#0B1120", anchor="e", cursor="hand2")
right_footer.grid(row=0, column=1, sticky="e")
right_footer.bind("<Button-1>", open_instagram)

window.update_idletasks()
_sw = window.winfo_screenwidth()
_sh = window.winfo_screenheight()
_rw = max(580, min(window.winfo_reqwidth() + 24, _sw - 80))
_rh = max(230, min(window.winfo_reqheight() + 16, _sh - 80))
window.minsize(min(480, _rw), _rh)
window.geometry(f"{_rw}x{_rh}+{(_sw - _rw)//2}+{(_sh - _rh)//2}")
window.mainloop()
