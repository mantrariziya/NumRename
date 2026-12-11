# MantOS NumRename

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/Tkinter-GUI-2563EB?style=for-the-badge&logo=python&logoColor=white)](https://docs.python.org/3/library/tkinter.html)
[![Pillow](https://img.shields.io/badge/Pillow-Icon_Support-059669?style=for-the-badge&logo=python&logoColor=white)](https://python-pillow.org/)

A collision-safe two-pass Tkinter batch renamer that converts all files in a folder into clean sequential numbers (`1.ext`, `2.ext`, ...) using temporary UUID filenames to prevent overwrite conflicts.

![MantOS NumRename Preview](screenshots/preview.png)

---

## Why This Project?

Renaming mixed files directly to `1.ext`, `2.ext`, `3.ext` in place causes filename collisions whenever `1.jpg` or `2.png` already exists in the folder.

* Performs a safe two-pass rename using unique `uuid.uuid4()` temporary prefixes before assigning final ordered numbers (`1.ext`, `2.ext`, ...).
* Preserves original file extensions automatically across every file in the directory.

---

## Features

| Feature | Description | Status |
|---|---|---|
| Two-Pass UUID Collision Guard | Stages files through unique `__temp_ram_<uuid>_` names before numbering so existing `1.ext` files never collide. | Complete |
| Extension Preservation | Sorts all files in the selected directory and keeps each file's original extension intact. | Complete |
| Responsive Dark Slate UI | High-DPI resizable layout with custom titlebar/taskbar icon and built-in Help dialog. | Complete |

---

## Tech Stack & Dependencies

| Layer | Technology | Purpose |
|---|---|---|
| Core GUI | Python `tkinter` (`filedialog`, `messagebox`) | Folder browser, status alerts, and Help dialog |
| Safe Renaming | Python `os` & `uuid` | Two-pass UUID staging and sequential numbering |
| App Icon | `Pillow` (`Image`, `ImageTk`) | High-DPI window and taskbar icon support |

---

## Project Structure

```text
MantOS NumRename/
├── MantOS_NumRename.py                    # Application source & entry point
├── LICENSE                                # MIT License
├── README.md                             
├── .gitignore                            
├── assets/
│   └── icons/
│       └── my_icon.ico
├── docs/
│   ├── HOW_TO_USE.txt
│   └── LICENSE.txt
├── MantOS - NumRename Setup.exe       # Signed Windows installer
└── screenshots/
    └── preview.png
```

---

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/mantrariziya/NumRename.git
   cd NumRename
   ```
2. Install required Python packages:
   ```bash
   pip install pillow
   ```
3. Run the application:
   ```bash
   python MantOS_NumRename.py
   ```
4. Optional (Windows): Install via `MantOS - NumRename Setup.exe` (also available in **Releases**).

---

## Author

Mantra Riziya

[![Portfolio](https://img.shields.io/badge/Portfolio-mantos.in-22D3EE?style=flat&logo=googlechrome&logoColor=white)](https://mantos.in)
[![GitHub](https://img.shields.io/badge/GitHub-mantrariziya-181717?style=flat&logo=github)](https://github.com/mantrariziya)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-mantra--riziya-0A66C2?style=flat&logo=linkedin)](https://linkedin.com/in/mantra-riziya-7aa1752b6)
[![Email](https://img.shields.io/badge/Email-riziyamantra@gmail.com-D14836?style=flat&logo=gmail)](mailto:riziyamantra@gmail.com)

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
