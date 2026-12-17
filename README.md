
# Python Dashboard Learning Environment

A ready-to-use Python development environment for learning
data analytics, visualization, and interactive dashboard
development using GitHub Codespaces.

Designed for students of Health, Demography, Biostatistics,
and Social Science programmes.

---

## 1. Project Objective

This environment helps students learn:

- Python programming fundamentals
- Data cleaning and processing
- Data analysis using Pandas
- Interactive visualization using Plotly
- Dashboard development using Streamlit
- Python programming using Jupyter Notebooks
- Basic version control using GitHub

No local Python installation is required when using
GitHub Codespaces.

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming |
| Pandas | Data processing and analysis |
| NumPy | Numerical calculations |
| Plotly | Interactive visualization |
| Streamlit | Dashboard development |
| OpenPyXL | Excel file processing |
| Matplotlib | Basic visualization |
| Seaborn | Statistical visualization |
| Jupyter | Interactive programming |
| GitHub Codespaces | Cloud development environment |
| Visual Studio Code | Code editor |

---

## 3. Getting Started

### Step 1: Create Your GitHub Account

Visit https://github.com and create a free GitHub account
if you do not already have one.

### Step 2: Create Your Own Repository

1. Open the template repository.
2. Click "Use this template".
3. Select "Create a new repository".
4. Enter your repository name.
5. Select Private as the repository visibility.
6. Click "Create repository".

### Step 3: Open GitHub Codespaces

1. Open your newly created repository.
2. Click the green "Code" button.
3. Select the "Codespaces" tab.
4. Click "Create codespace on main".
5. Wait for the development environment to initialize.

Python, required libraries, VS Code extensions, and the
Jupyter kernel will be configured automatically.

Wait until the environment setup completion message appears.

---

## 4. Verify the Python Environment

Open the terminal and execute:

```bash
python --version
```

Expected Python version: 3.12.x

Check the Python interpreter:

```bash
which python
```

The path should point to the project's `.venv/bin/python`.

Verify installed dependencies:

```bash
python -m pip check
```

Expected output:

```text
No broken requirements found.
```

If the virtual environment is not active, execute:

```bash
source .venv/bin/activate
```

---

## 5. Run Your First Python Program

Create a file named `hello.py`.

Write the following code:

```python
print("Welcome to Python Data Analytics!")
```

Run the program:

```bash
python hello.py
```

Expected output:

```text
Welcome to Python Data Analytics!
```

---

## 6. Working with Jupyter Notebooks

1. Create a file named `practice.ipynb`.
2. Click "Select Kernel".
3. Select "Python (Dashboard Environment)" or the
   project's `.venv` Python interpreter.
4. Create a code cell.
5. Write and execute your Python code.

Example:

```python
import pandas as pd

data = {
    "State": ["Maharashtra", "Gujarat", "Goa"],
    "Value": [85, 90, 95]
}

df = pd.DataFrame(data)

df
```

---

## 7. Run a Streamlit Application

Create a file named `app.py`.

Write the following code:

```python
import streamlit as st

st.title("My First Dashboard")

st.write("Welcome to Streamlit!")
```

Execute:

```bash
python -m streamlit run app.py
```

The application runs on port 8501.

Open the forwarded application URL from the Ports tab
if the browser does not open automatically.

Keep port visibility set to Private during development.

To stop the application, press Ctrl+C in the terminal.

---

## 8. NFHS Insights Educational Project

Students may add the NFHS Insights project files provided
by their academic mentor.

The project demonstrates:

- Excel data loading
- Data cleaning and standardization
- Missing-value handling
- Survey round comparisons
- Urban-Rural comparisons
- State-wise analysis
- Interactive charts
- Excel report generation
- Descriptive research insights

After adding the required project files and authorized
dataset, execute:

```bash
python -m streamlit run dashboard.py
```

NFHS Insights is an educational project and is not
the official NFHS portal.

---

## 9. Environment Configuration Files

| File | Purpose |
|---|---|
| requirements.txt | Dashboard dependencies |
| requirements-dev.txt | Learning and development dependencies |
| requirements-lock.txt | Installed package version snapshot |
| setup.sh | Automated environment setup |
| .devcontainer/devcontainer.json | Codespaces configuration |
| .vscode/settings.json | VS Code workspace settings |
| .gitignore | Exclude unnecessary and sensitive files |

The main library versions are pinned to maintain
consistency across student environments.

---

## 10. Reinstall or Repair the Environment

If the required libraries are missing, execute:

```bash
bash setup.sh
```

The setup script will:

1. Verify Python 3.12.
2. Create the virtual environment if required.
3. Activate the virtual environment.
4. Install the required libraries.
5. Configure the Jupyter kernel.
6. Verify dependency compatibility.

---

## 11. Save Your Project

Save your files regularly.

Use the Source Control panel in VS Code to review,
stage, commit, and push your project changes.

Alternatively, use Git commands in the terminal.

Check changed files:

```bash
git status
```

Stage an approved file:

```bash
git add hello.py
```

Commit the changes:

```bash
git commit -m "Add first Python program"
```

Push the changes:

```bash
git push
```

Always review files before committing or pushing.

---

## 12. Manage Codespaces Usage

GitHub Codespaces usage is subject to account limits
and available compute and storage allowances.

To avoid unnecessary usage:

- Use the 2-core machine configuration.
- Stop Streamlit when it is not required.
- Commit and push your work regularly.
- Stop the Codespace after completing your session.
- Avoid creating unnecessary Codespaces.
- Delete unused Codespaces only after saving your work.

Closing the browser does not necessarily stop
the running Codespace immediately.

Manage your Codespaces at:

https://github.com/codespaces

---

## 13. Deploy a Streamlit Dashboard

A completed dashboard can be deployed using
Streamlit Community Cloud.

Visit:

https://share.streamlit.io

General deployment steps:

1. Save the dashboard in your GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Create a new application.
4. Select your repository and branch.
5. Select the main Python application file.
6. Select Python 3.12 if available.
7. Deploy the application.
8. Verify the deployed dashboard.

Use only datasets approved for online deployment.

---

## 14. Data Security and Responsible Usage

- Never upload passwords or API keys.
- Never upload confidential or restricted datasets.
- Use authorized public or synthetic datasets.
- Review all files before committing changes.
- Keep personal project repositories private.
- Respect data ownership and usage conditions.
- Follow institutional data security policies.

The `.gitignore` file helps prevent accidental tracking
of selected files, but it is not a security guarantee.

---

## 15. Learning Roadmap

| Session | Topic |
|---|---|
| Day 01 | Development environment setup |
| Day 02 | Python fundamentals |
| Day 03 | Functions and modules |
| Day 04 | Data processing with Pandas |
| Day 05 | Data visualization with Plotly |
| Day 06 | Streamlit dashboard components |
| Day 07 | Dashboard integration and deployment |

---

## 16. Academic Support

For academic or technical assistance, contact
your assigned academic mentor.

---

## Educational Purpose

This environment is designed for academic learning,
practical exercises, and educational dashboard development.

**Learn Python. Explore Data. Build Dashboards.**
