# Streamlit Application — Complete Setup and Run Guide

**Project:** `tutedude-genai`  
**Operating system:** Windows  
**Terminal:** PowerShell (including the VS Code integrated terminal)  
**Project root:** `E:\Projects\tutedude-genai`  
**Application:** Product Form (`app_product_form.py`)

## 1. Purpose

This document explains how to install, configure, run, stop, and troubleshoot a Streamlit application in the existing Python virtual environment. In this project, the source folder named `streamlit` conflicts with the installed Python package named `streamlit`. Rename the **source folder**, not the installed package.

## 2. Expected project structure

After the rename:

```text
E:\Projects\tutedude-genai\
├── docs\
│   └── STREAMLIT_RUN_GUIDE.md
├── streamlit_apps\
│   └── app_product_form.py
├── Include\
├── Lib\
├── Scripts\
│   ├── Activate.ps1
│   └── python.exe
├── pyvenv.cfg
├── requirements.txt
└── Assignment_8_Python_Streamlit_Basic_App_Building.ipynb
```

> **Important:** Your last verified file path was `E:\Projects\tutedude-genai\streamlit\app_product_form.py`. The instructions below move it to `streamlit_apps`; do not assume that the rename has already occurred.

## 3. Open the project directory

In PowerShell:

```powershell
Set-Location 'E:\Projects\tutedude-genai'
Get-Location
```

In VS Code, choose **File > Open Folder** and open `E:\Projects\tutedude-genai`. Open **Terminal > New Terminal**.

## 4. Activate the existing Python virtual environment

The project already contains `Scripts\Activate.ps1` and `pyvenv.cfg`, so you do **not** need to create a second virtual environment.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\Scripts\Activate.ps1
```

The prompt should start with `(tutedude-genai)`. Verify the interpreter:

```powershell
python -c "import sys; print(sys.executable)"
```

Expected location:

```text
E:\Projects\tutedude-genai\Scripts\python.exe
```

**Alternative without activating:** invoke `\.\Scripts\python.exe` directly, such as `\.\Scripts\python.exe -m pip --version`.

## 5. Resolve the `streamlit` folder naming conflict

The previous error was:

```text
AttributeError: module 'streamlit' has no attribute 'title'
```

A local folder `streamlit` may shadow the actual installed Streamlit library, especially when you run a Python file directly from inside that folder.

First, check the directory and file:

```powershell
Test-Path '.\streamlit\app_product_form.py'
Test-Path '.\streamlit_apps\app_product_form.py'
Get-ChildItem -Path . -Filter 'app_product_form.py' -Recurse -File | Select-Object FullName
```

**Case A — `streamlit` exists and `streamlit_apps` does not:**

```powershell
Rename-Item -Path '.\streamlit' -NewName 'streamlit_apps'
```

**Case B — both directories exist:** Do **not** rename or overwrite either directory blindly. Inspect their contents first:

```powershell
Get-ChildItem '.\streamlit' -Recurse
Get-ChildItem '.\streamlit_apps' -Recurse
```

Move the app into `streamlit_apps` only after reviewing whether a file with the same name exists:

```powershell
# Use only if the destination file does not already exist.
Move-Item '.\streamlit\app_product_form.py' '.\streamlit_apps\app_product_form.py'
```

After confirming everything from the original directory has been moved, rename or delete that obsolete source directory if appropriate. Avoid deleting your work.

Verify the final path:

```powershell
Test-Path '.\streamlit_apps\app_product_form.py'
```

It must return `True` before you run the app.

## 6. Install Streamlit

Within the activated environment:

```powershell
python -m pip install --upgrade pip
python -m pip install streamlit
```

Or, if `requirements.txt` has the appropriate project dependencies:

```powershell
python -m pip install -r requirements.txt
```

To ensure Streamlit is recorded as a project dependency, add `streamlit` to `requirements.txt` if it is not already listed. Do not duplicate an existing pinned dependency or unnecessarily replace other requirements.

Verify:

```powershell
python -m pip show streamlit
python -c "import streamlit as st; print(st.__version__); print(st.__file__); print('Has title:', hasattr(st, 'title'))"
```

The `__file__` path should point inside `Lib\site-packages\streamlit`, and `Has title:` should display `True`.

The `[notice] To update, run: python.exe -m pip install --upgrade pip` message is informational, not a Streamlit runtime error.

## 7. Product Form source code

File: `streamlit_apps\app_product_form.py`

```python
import streamlit as st

st.title("Product Form")
st.write("Enter product details in the sidebar.")

product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "Category", ["Electronics", "Clothing", "Books", "Grocery"]
)
price = st.sidebar.number_input("Price", min_value=0.0, value=0.0)

if st.sidebar.button("Add Product"):
    if product_name.strip():
        st.success("Product added successfully!")
        st.write("Product Name:", product_name)
        st.write("Category:", category)
        st.write("Price:", price)
    else:
        st.error("Please enter a product name.")
```

## 8. Run the application (recommended command)

From the **project root** after activation:

```powershell
python -m streamlit run '.\streamlit_apps\app_product_form.py'
```

Alternatively, use an absolute path:

```powershell
python -m streamlit run 'E:\Projects\tutedude-genai\streamlit_apps\app_product_form.py'
```

Streamlit typically prints something resembling:

```text
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

Open the **Local URL printed in your terminal**. `8501` is the typical port, but Streamlit may use another port if it is unavailable.

**Do not launch this project using** `python .\streamlit_apps\app_product_form.py`. That does not start the normal Streamlit web server/runtime. Use `python -m streamlit run ...`.

## 9. Validate the app manually

1. Open the Local URL shown by Streamlit.
2. Confirm that **Product Form** is displayed in the main page.
3. In the sidebar, enter **Product Name:** `Laptop`.
4. Choose **Category:** `Electronics`.
5. Enter **Price:** `45000`.
6. Click **Add Product**.
7. Confirm the success message and three submitted values appear.
8. Clear the product name and click **Add Product** again.
9. Confirm the validation message: `Please enter a product name.`

The example demonstrates form entry and display. It **does not persist products** to a database or file; the message “Product added successfully!” does not mean a product was stored.

## 10. Stop and restart Streamlit

In the terminal running the app, press **Ctrl+C** to stop the server. To restart, rerun:

```powershell
python -m streamlit run '.\streamlit_apps\app_product_form.py'
```

While the server is running, saving edits to the Python script normally triggers a reload or offers to rerun the app.

## 11. Common errors and fixes

### A. `AttributeError: module 'streamlit' has no attribute 'title'`

**Likely cause:** Local folder or file named `streamlit` shadows the installed package.

**Fix:** Rename the project folder to `streamlit_apps` and check the imported path:

```powershell
python -c "import streamlit as st; print(st.__file__)"
```

Also check for a local file named `streamlit.py` and rename it if necessary. Restart the Python/VS Code terminal session after a rename if imports still appear stale.

### B. `Error: Invalid value: File does not exist: streamlit_apps\app_product_form.py`

**Cause:** The file was still in the old directory, or your terminal is in the wrong working directory.

**Fix:**

```powershell
Get-Location
Get-ChildItem -Path . -Filter 'app_product_form.py' -Recurse -File | Select-Object FullName
```

Use the path printed by this search, and rename the conflicting source directory as described in Section 5.

### C. `ModuleNotFoundError: No module named 'streamlit'`

**Cause:** Streamlit is not installed in the interpreter being used.

**Fix:**

```powershell
python -m pip install streamlit
python -c "import sys; print(sys.executable)"
```

Ensure you run the same interpreter for both installation and app startup.

### D. `streamlit` is not recognized as a command

You can bypass PATH/console-script issues by using:

```powershell
python -m streamlit run '.\streamlit_apps\app_product_form.py'
```

### E. PowerShell script execution is disabled

Use a process-scoped policy for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\Scripts\Activate.ps1
```

Or run the environment Python directly without activation:

```powershell
.\Scripts\python.exe -m streamlit run '.\streamlit_apps\app_product_form.py'
```

### F. Browser cannot connect / port is busy

Check terminal output for the actual Local URL. If needed, try another port:

```powershell
python -m streamlit run '.\streamlit_apps\app_product_form.py' --server.port 8502
```

Open `http://localhost:8502` if that is the printed Local URL.

### G. `pip` update notice

The message about upgrading pip is just a notice. You may update it in the selected environment with:

```powershell
python -m pip install --upgrade pip
```

### H. VS Code uses the wrong interpreter

In VS Code choose **Python: Select Interpreter**, then choose:

```text
E:\Projects\tutedude-genai\Scripts\python.exe
```

Reopen the integrated terminal if needed and recheck `sys.executable`.

## 12. Command reference

| Action | PowerShell command |
|---|---|
| Go to project | `cd 'E:\Projects\tutedude-genai'` |
| Activate environment | `.\Scripts\Activate.ps1` |
| Install package | `python -m pip install streamlit` |
| Check file | `Test-Path '.\streamlit_apps\app_product_form.py'` |
| Verify import | `python -c "import streamlit as st; print(st.__file__)"` |
| Run app | `python -m streamlit run '.\streamlit_apps\app_product_form.py'` |
| Run on another port | `python -m streamlit run '.\streamlit_apps\app_product_form.py' --server.port 8502` |
| Stop app | `Ctrl+C` in the running terminal |
| Deactivate venv | `deactivate` |

## 13. Quick start for subsequent sessions

After the directory has been correctly renamed and Streamlit installed, run these **three commands** each time you return to the project:

```powershell
cd 'E:\Projects\tutedude-genai'
.\Scripts\Activate.ps1
python -m streamlit run '.\streamlit_apps\app_product_form.py'
```

If PowerShell prevents activation, execute the process-scoped policy command from Section 4 first.

## 14. Git considerations

The original directory may already be tracked in Git. After renaming, review the status:

```powershell
git status --short
```

Stage and commit only intentional changes. Do not commit the virtual environment directories (`Scripts`, `Lib`, `Include`) or secrets. Keep dependencies recorded in `requirements.txt` and respect your repository's `.gitignore`.

---

**Main takeaway:** Avoid naming your own source directory `streamlit`, install Streamlit in the same environment that runs the application, and launch it with **`python -m streamlit run <script>`**.
