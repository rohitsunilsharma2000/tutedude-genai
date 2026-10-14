# Python Virtual Environment & Jupyter Setup

> **Purpose:** Create an isolated Python environment, install project requirements, and use the environment as the Python kernel for Jupyter notebooks in Visual Studio Code (VS Code).

## 1. Create a Python Virtual Environment

Open a terminal in your project folder and run:

```bash
python -m venv your_env_name
```

For example, to create an environment named `.venv`:

```bash
python -m venv .venv
```

**Note:** Replace `your_env_name` with your preferred folder name. The command `python -m venv` needs an environment name or path.

## 2. Activate the Virtual Environment

Choose the command that matches your operating system and terminal:

| Operating system / terminal | Command |
| --- | --- |
| Windows — Command Prompt (cmd) | `.venv\Scripts\activate` |
| Windows — PowerShell | `.venv\Scripts\Activate.ps1` |
| macOS / Linux — bash or zsh | `source .venv/bin/activate` |

After activation, the terminal usually shows `(.venv)` before the command prompt.

## 3. Install Project Requirements

If your project contains a `requirements.txt` file, install its dependencies **after activating** the virtual environment:

```bash
python -m pip install -r requirements.txt
```

When you have finished working, deactivate the environment:

```bash
deactivate
```

## 4. Configure Jupyter Notebook in VS Code

1. Open **Visual Studio Code**.
2. Go to **Extensions** in the left sidebar (`Ctrl + Shift + X`).
3. Install **Python** by Microsoft.
4. Install **Jupyter** by Microsoft.
5. Open the **Command Palette**:
   - **Windows/Linux:** `Ctrl + Shift + P`
   - **macOS:** `Cmd + Shift + P`
6. Search for **`Jupyter: Create New Jupyter Notebook`** and select it.
7. In the new notebook, select **Select Kernel** in the top-right corner.
8. Select **Python Environments** and choose the environment you created (for example, `.venv`).
9. Add a Python cell and test it:

   ```python
   print("Hello, Jupyter!")
   ```

If VS Code asks to install a required kernel package, follow its installation prompt for your selected environment.

## Quick Command Reference

```powershell
# Create a virtual environment
python -m venv .venv

# Activate it in Windows PowerShell
.venv\Scripts\Activate.ps1

# Install dependencies (when requirements.txt exists)
python -m pip install -r requirements.txt

# Leave the environment
deactivate
```

**Reminder:** Activation commands differ between Windows and macOS/Linux. Select the environment you activated when choosing the notebook kernel in VS Code.
