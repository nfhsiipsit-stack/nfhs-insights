
#!/usr/bin/env bash

# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: setup.sh
# ============================================================

# Purpose:
# Automatically configure the Python development environment
# for students using GitHub Codespaces.


# ------------------------------------------------------------
# 1. ENABLE SAFE SCRIPT EXECUTION
# -e: Stop execution if a command fails.
# -u: Report an error when an undefined variable is used.
# pipefail: Detect failures inside command pipelines.
# ------------------------------------------------------------

set -euo pipefail


# ------------------------------------------------------------
# 2. SET PROJECT DIRECTORY
# Move to the directory containing this setup script.
# This ensures that project files are accessed correctly.
# ------------------------------------------------------------

cd "$(dirname "$0")"

echo "========================================"
echo " Python Dashboard Environment Setup"
echo "========================================"


# ------------------------------------------------------------
# 3. VERIFY PYTHON VERSION
# Purpose: Ensure that all students use Python 3.12.
# ------------------------------------------------------------

echo "Checking Python version..."

python3 --version

python3 -c 'import sys; assert sys.version_info[:2] == (3, 12), "Python 3.12 is required"'


# ------------------------------------------------------------
# 4. CREATE PYTHON VIRTUAL ENVIRONMENT
# Purpose: Keep project libraries separate from system Python.
#
# Create the .venv directory only if it does not already exist.
# ------------------------------------------------------------

echo "Creating virtual environment..."

if [ ! -d ".venv" ]; then

    python3 -m venv .venv

fi


# ------------------------------------------------------------
# 5. ACTIVATE VIRTUAL ENVIRONMENT
# Purpose: Use Python and pip from the project environment
# during this setup script.
# ------------------------------------------------------------

echo "Activating virtual environment..."

source .venv/bin/activate


# ------------------------------------------------------------
# 6. UPGRADE PACKAGE INSTALLER
# pip is Python's package installer.
# Upgrade pip before installing project libraries.
# ------------------------------------------------------------

echo "Upgrading pip..."

python -m pip install --upgrade pip


# ------------------------------------------------------------
# 7. INSTALL REQUIRED LIBRARIES
# requirements.txt: Dashboard dependencies.
# requirements-dev.txt: Dashboard and learning dependencies.
#
# Install all libraries required for student development.
# ------------------------------------------------------------

echo "Installing required libraries..."

python -m pip install -r requirements-dev.txt


# ------------------------------------------------------------
# 8. CONFIGURE JUPYTER KERNEL
# Purpose: Allow Jupyter Notebooks to use the project's
# virtual environment and installed Python libraries.
# ------------------------------------------------------------

echo "Configuring Jupyter kernel..."

python -m ipykernel install --user \
    --name dashboard-env \
    --display-name "Python (Dashboard Environment)"


# ------------------------------------------------------------
# 9. VERIFY INSTALLED DEPENDENCIES
# pip check verifies dependency compatibility.
# Import verification checks whether libraries can be loaded.
# ------------------------------------------------------------

echo "Verifying installed dependencies..."

python -m pip check

python -c "import pandas, numpy, plotly, streamlit, openpyxl, matplotlib, seaborn, ipykernel; print('All required libraries imported successfully.')"


# ------------------------------------------------------------
# 10. DISPLAY SETUP COMPLETION MESSAGE
# ------------------------------------------------------------

echo "========================================"
echo " Environment setup completed!"
echo " Python, libraries and Jupyter are ready."
echo " Happy Learning!"
echo "========================================"


# ============================================================
# END OF ENVIRONMENT SETUP
# ============================================================
