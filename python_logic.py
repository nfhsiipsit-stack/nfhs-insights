
# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: python_logic.py
# ============================================================


# ============================================================
# DAY 02: PYTHON FUNDAMENTALS
# ============================================================


# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# Python Concept: Variables and Strings
# Purpose: Store basic project information.
# Dashboard Use: Project name and data source.
# ------------------------------------------------------------

PROJECT_NAME = "NFHS Insights"

DATA_FILE = "india_excel.xlsx"


# ------------------------------------------------------------
# 2. DASHBOARD FILTER OPTIONS
# Python Concept: Lists
# Purpose: Store multiple selection options.
# Dashboard Use: Dropdown menus and dashboard filters.
# ------------------------------------------------------------

SURVEY_ROUNDS = ["NFHS-4", "NFHS-5"]

RESIDENCE_OPTIONS = ["Urban", "Rural", "Total"]

GEOGRAPHY_OPTIONS = ["India", "States/UTs", "All"]


# ------------------------------------------------------------
# 3. FIXED IDENTIFICATION COLUMNS
# Python Concept: Tuple
# Purpose: Store fixed identification column names.
# Dashboard Use: Identify records during data processing.
# ------------------------------------------------------------

ID_COLUMNS = ("States/UTs", "Round", "Year", "Location")


# ------------------------------------------------------------
# 4. INDICATOR NAME MAPPING
# Python Concept: Dictionary
# Key: Indicator number
# Value: Indicator name
# Dashboard Use: Display readable indicator names.
# ------------------------------------------------------------

INDICATOR_NAMES = {
    7: "Electricity",
    8: "Improved Drinking Water",
    9: "Improved Sanitation",
    10: "Clean Cooking Fuel",
    11: "Iodized Salt",
    12: "Health Insurance",
    25: "Neonatal Mortality Rate",
    26: "Infant Mortality Rate",
    27: "Under-five Mortality Rate",
    57: "Full Vaccination",
    81: "Stunting",
    82: "Wasting",
    83: "Severe Wasting",
    84: "Underweight",
    85: "Overweight"
}


# ------------------------------------------------------------
# 5. INDICATOR CATEGORIES
# Python Concept: List
# Purpose: Organize indicators into categories.
# Dashboard Use: Category buttons and selection menus.
# ------------------------------------------------------------

INDICATOR_GROUPS = [
    "Household Characteristics",
    "Child Mortality",
    "Child Vaccination",
    "Child Nutrition"
]


# ------------------------------------------------------------
# 6. CATEGORY-WISE INDICATOR MAPPING
# Python Concept: Dictionary with Lists as Values
# Key: Category name
# Value: List of indicator numbers
# Dashboard Use: Category-wise indicator selection.
# ------------------------------------------------------------

INDICATOR_GROUP_MAP = {
    "Household Characteristics": [7, 8, 9, 10, 11, 12],
    "Child Mortality": [25, 26, 27],
    "Child Vaccination": [57],
    "Child Nutrition": [81, 82, 83, 84, 85]
}


# ------------------------------------------------------------
# 7. INDICATOR MEASUREMENT UNITS
# Python Concept: Dictionary
# Key: Indicator number
# Value: Measurement unit
# Dashboard Use: Display correct units in charts and cards.
# ------------------------------------------------------------

INDICATOR_UNITS = {
    7: "%",
    8: "%",
    9: "%",
    10: "%",
    11: "%",
    12: "%",
    25: "per 1,000 live births",
    26: "per 1,000 live births",
    27: "per 1,000 live births",
    57: "%",
    81: "%",
    82: "%",
    83: "%",
    84: "%",
    85: "%"
}


# ============================================================
# END OF DAY 02
# ============================================================



# ============================================================
# DAY 03: FUNCTIONS AND MODULES
# ============================================================


# ------------------------------------------------------------
# 8. RETRIEVE INDICATOR NAMES BY CATEGORY
# Python Concepts:
# - Function definition
# - Parameter
# - Dictionary access
# - List
# - For loop
# - append() method
# - Return statement
#
# Input: Category name
# Output: List of indicator names
# Dashboard Use: Populate category-wise indicator options.
# ------------------------------------------------------------

def get_indicator_names(category):

    # Retrieve indicator numbers for the selected category
    numbers = INDICATOR_GROUP_MAP[category]

    # Create an empty list to store indicator names
    names = []

    # Retrieve the name of each indicator
    for number in numbers:

        # Add the indicator name to the list
        names.append(INDICATOR_NAMES[number])

    # Return the completed list
    return names


# ------------------------------------------------------------
# 9. RETRIEVE INDICATOR MEASUREMENT UNIT
# Python Concepts:
# - Function definition
# - Parameter
# - Dictionary access
# - Return statement
#
# Input: Indicator number
# Output: Measurement unit
# Dashboard Use: Display the correct indicator unit.
# ------------------------------------------------------------

def get_indicator_unit(number):

    return INDICATOR_UNITS[number]


# ============================================================
# END OF DAY 03
# Core Python logic completed.
# NEXT SESSION: Data Processing with Pandas
# ============================================================
