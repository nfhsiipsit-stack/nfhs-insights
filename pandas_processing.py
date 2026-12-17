
# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: pandas_processing.py
# ============================================================


# ============================================================
# DAY 04: DATA PROCESSING WITH PANDAS
# ============================================================


# ------------------------------------------------------------
# 1. IMPORT REQUIRED MODULES
# Python Concept: Modules and Imports
# Pandas Concept: Importing the Pandas library
# Purpose: Access Pandas functions and project configuration.
# Dashboard Use: Load and process NFHS survey data.
# ------------------------------------------------------------

import pandas as pd

from python_logic import (
    DATA_FILE,
    ID_COLUMNS,
    SURVEY_ROUNDS,
    RESIDENCE_OPTIONS,
    INDICATOR_NAMES,
    INDICATOR_GROUP_MAP,
    INDICATOR_UNITS
)

# Convert the tuple into a list for Pandas column selection
ID_COLUMNS = list(ID_COLUMNS)


# ------------------------------------------------------------
# 2. LOAD EXCEL DATASET
# Pandas Concepts:
# - read_excel()
# - DataFrame
# - header parameter
#
# Input: Excel dataset
# Output: Pandas DataFrame
# Dashboard Use: Load the original NFHS survey data.
# ------------------------------------------------------------

def load_data():

    # Read the Excel file using the fourth row as column names
    # Python counting starts from zero, so header=3 means row 4
    df = pd.read_excel(DATA_FILE, header=3)

    # Return the loaded DataFrame
    return df


# ------------------------------------------------------------
# 3. FILL MISSING IDENTIFICATION VALUES
# Pandas Concepts:
# - copy()
# - Column selection
# - ffill() - Forward Fill
#
# Input: Original DataFrame
# Output: DataFrame with filled identification values
# Dashboard Use: Identify the state, survey round and year
# for each record.
# ------------------------------------------------------------

def fill_identification_values(df):

    # Create a copy to avoid modifying the original DataFrame
    df = df.copy()

    # Select columns that contain missing identification values
    columns = ["States/UTs", "Round", "Year"]

    # Fill missing cells using the previous available value
    df[columns] = df[columns].ffill()

    return df


# ------------------------------------------------------------
# 4. CLEAN AND PREPARE DASHBOARD DATA
# Pandas Concepts:
# - Column cleaning
# - Missing value handling
# - Text standardization
# - Data filtering
# - Column renaming
# - Data transformation
# - Numeric conversion
# - Conditional assignment
# - Data mapping
# - Duplicate detection
#
# Input: Original Excel dataset
# Output: Cleaned and structured DataFrame
# Dashboard Use: Prepare data for filters, cards and charts.
# ------------------------------------------------------------

def load_dashboard_data():

    # --------------------------------------------------------
    # 4.1 Load the original dataset
    # --------------------------------------------------------

    df = load_data()


    # --------------------------------------------------------
    # 4.2 Clean column names
    # Convert column names into strings.
    # Remove extra spaces from the beginning and end.
    # --------------------------------------------------------

    df.columns = df.columns.astype(str).str.strip()


    # --------------------------------------------------------
    # 4.3 Remove completely empty rows
    # how="all" removes a row only when all its values are missing.
    # --------------------------------------------------------

    df = df.dropna(how="all")


    # --------------------------------------------------------
    # 4.4 Fill missing identification values
    # Copy the previous state, survey round and year
    # into their corresponding empty cells.
    # --------------------------------------------------------

    df = fill_identification_values(df)


    # --------------------------------------------------------
    # 4.5 Clean identification columns
    # Convert identification values into strings.
    # Remove unnecessary spaces from each value.
    # --------------------------------------------------------

    for column in ID_COLUMNS:

        df[column] = df[column].astype("string").str.strip()


    # --------------------------------------------------------
    # 4.6 Standardize text values
    #
    # upper(): Convert text into uppercase.
    # title(): Capitalize the first letter of each word.
    #
    # Examples:
    # nfhs-4 -> NFHS-4
    # urban -> Urban
    # maharashtra -> Maharashtra
    # --------------------------------------------------------

    df["Round"] = df["Round"].str.upper()

    df["Location"] = df["Location"].str.title()

    df["States/UTs"] = df["States/UTs"].str.title()


    # --------------------------------------------------------
    # 4.7 Keep valid survey records
    #
    # isin() checks whether a value exists in a given list.
    # Keep only the required NFHS rounds and residence types.
    # --------------------------------------------------------

    df = df[df["Round"].isin(SURVEY_ROUNDS)]

    df = df[df["Location"].isin(RESIDENCE_OPTIONS)]


    # --------------------------------------------------------
    # 4.8 Rename indicator columns
    #
    # Original column example:
    # "7. Households with electricity"
    #
    # New column name:
    # "Electricity"
    #
    # Use indicator numbers to find readable indicator names.
    # --------------------------------------------------------

    # Create an empty dictionary for column name mapping
    rename_map = {}

    # Process each column name
    for column in df.columns:

        # Extract the text before the first dot
        number = column.split(".")[0]

        # Check whether the extracted text contains only digits
        if number.isdigit():

            # Convert the string into an integer
            number = int(number)

            # Check whether the indicator exists in our mapping
            if number in INDICATOR_NAMES:

                # Store the original and new column names
                rename_map[column] = INDICATOR_NAMES[number]

    # Rename columns using the prepared dictionary
    df = df.rename(columns=rename_map)


    # --------------------------------------------------------
    # 4.9 Select required indicators
    #
    # values() retrieves all values from a dictionary.
    # list() converts them into a Python list.
    # --------------------------------------------------------

    indicators = list(INDICATOR_NAMES.values())


    # --------------------------------------------------------
    # 4.10 Convert wide data into long data
    #
    # Wide format:
    # Each indicator has a separate column.
    #
    # Long format:
    # Indicator names and values are stored in separate columns.
    #
    # melt() converts wide-format data into long-format data.
    # --------------------------------------------------------

    df = df.melt(
        id_vars=ID_COLUMNS,
        value_vars=indicators,
        var_name="Indicator",
        value_name="Raw Value"
    )


    # --------------------------------------------------------
    # 4.11 Convert indicator values into numbers
    #
    # Preserve the original values as cleaned text.
    # Convert valid numeric text into numbers.
    #
    # errors="coerce" converts invalid numeric values into NaN.
    # Examples: "na", "*" and other non-numeric values.
    # --------------------------------------------------------

    raw_text = df["Raw Value"].astype("string").str.strip()

    df["Value"] = pd.to_numeric(raw_text, errors="coerce")


    # --------------------------------------------------------
    # 4.12 Identify missing and non-numeric values
    #
    # loc[] updates selected rows and columns.
    # isna() identifies missing values.
    #
    # Keep missing values separate from actual zero values.
    # --------------------------------------------------------

    # Initially mark all records as available
    df["Data Status"] = "Available"

    # Identify missing or invalid numeric values
    df.loc[df["Value"].isna(), "Data Status"] = "Missing or non-numeric"

    # Identify values marked as "na" or "NA"
    df.loc[raw_text.str.lower() == "na", "Data Status"] = "Not available"

    # Identify values marked with an asterisk
    df.loc[raw_text == "*", "Data Status"] = "Suppressed / flagged"


    # --------------------------------------------------------
    # 4.13 Prepare category and measurement unit mappings
    #
    # Python Concepts:
    # - Dictionary
    # - items()
    # - Nested for loop
    #
    # Create mappings using indicator names as dictionary keys.
    # --------------------------------------------------------

    category_map = {}

    unit_map = {}

    # Process each category and its indicator numbers
    for category, numbers in INDICATOR_GROUP_MAP.items():

        # Process each indicator number in the category
        for number in numbers:

            # Retrieve the indicator name
            name = INDICATOR_NAMES[number]

            # Store the category for the indicator
            category_map[name] = category

            # Store the measurement unit for the indicator
            unit_map[name] = INDICATOR_UNITS[number]


    # --------------------------------------------------------
    # 4.14 Add category and unit columns
    #
    # map() replaces each indicator name with its
    # corresponding category or measurement unit.
    # --------------------------------------------------------

    df["Category"] = df["Indicator"].map(category_map)

    df["Unit"] = df["Indicator"].map(unit_map)


    # --------------------------------------------------------
    # 4.15 Check duplicate records
    #
    # Each combination of state, survey round, residence
    # and indicator should appear only once.
    #
    # duplicated(): Identifies duplicate records.
    # any(): Checks whether at least one duplicate exists.
    # raise: Stops processing and reports an error.
    # --------------------------------------------------------

    key_columns = [
        "States/UTs",
        "Round",
        "Location",
        "Indicator"
    ]

    if df.duplicated(subset=key_columns).any():

        raise ValueError("Duplicate indicator records found.")


    # --------------------------------------------------------
    # 4.16 Reset DataFrame index
    #
    # Create a new sequential index.
    # drop=True prevents the old index becoming a column.
    # --------------------------------------------------------

    return df.reset_index(drop=True)


# ------------------------------------------------------------
# 5. FILTER DASHBOARD DATA
# Pandas Concepts:
# - Boolean filtering
# - isin()
# - copy()
#
# Input: DataFrame and selected filter options
# Output: Filtered DataFrame
# Dashboard Use: Display data based on user selections.
# ------------------------------------------------------------

def filter_data(df, rounds, states, locations, indicators):

    # Filter selected NFHS survey rounds
    df = df[df["Round"].isin(rounds)]

    # Filter selected states or union territories
    df = df[df["States/UTs"].isin(states)]

    # Filter selected residence types
    df = df[df["Location"].isin(locations)]

    # Filter selected indicators
    df = df[df["Indicator"].isin(indicators)]

    # Return an independent copy of the filtered data
    return df.copy()


# ------------------------------------------------------------
# 6. GET LIST OF STATES AND UNION TERRITORIES
# Python Concepts:
# - if condition
# - remove()
# - sorted()
#
# Pandas Concepts:
# - dropna()
# - unique()
# - tolist()
#
# Input: DataFrame
# Output: Alphabetically sorted list of States/UTs
# Dashboard Use: Populate the state selection dropdown.
# ------------------------------------------------------------

def get_states(df):

    # Remove missing values and retrieve unique state names
    states = df["States/UTs"].dropna().unique().tolist()

    # Remove India because it is a national-level record
    if "India" in states:

        states.remove("India")

    # Return state names in alphabetical order
    return sorted(states)


# ------------------------------------------------------------
# 7. COMPARE NFHS SURVEY ROUNDS
# Pandas Concepts:
# - pivot()
# - reindex()
# - Column calculations
# - reset_index()
#
# Input: Filtered DataFrame
# Output: NFHS-4 and NFHS-5 comparison table
# Dashboard Use: Display survey comparisons and changes.
#
# Expected input:
# One state, one residence type and selected indicators.
# ------------------------------------------------------------

def compare_rounds(df):

    # Convert survey rounds into separate columns
    table = df.pivot(
        index="Indicator",
        columns="Round",
        values="Value"
    )

    # Ensure both survey columns exist in the required order
    table = table.reindex(columns=SURVEY_ROUNDS)

    # Calculate the difference between NFHS-5 and NFHS-4
    table["Change"] = table["NFHS-5"] - table["NFHS-4"]

    # Remove the column axis name
    table.columns.name = None

    # Convert Indicator from an index into a regular column
    return table.reset_index()


# ------------------------------------------------------------
# 8. COMPARE URBAN AND RURAL ESTIMATES
# Pandas Concepts:
# - pivot()
# - reindex()
# - Column calculations
#
# Input: Filtered DataFrame
# Output: Urban and Rural comparison table
# Dashboard Use: Display residence-wise differences.
#
# Expected input:
# One state, one survey round and selected indicators.
# ------------------------------------------------------------

def compare_residence(df):

    # Convert residence types into separate columns
    table = df.pivot(
        index="Indicator",
        columns="Location",
        values="Value"
    )

    # Keep Urban and Rural columns in the required order
    table = table.reindex(columns=["Urban", "Rural"])

    # Calculate the difference between Urban and Rural values
    table["Urban–Rural Gap"] = table["Urban"] - table["Rural"]

    # Remove the column axis name
    table.columns.name = None

    # Convert Indicator from an index into a regular column
    return table.reset_index()


# ------------------------------------------------------------
# 9. CALCULATE SURVEY CHANGE AND DIRECTION
# Pandas Concepts:
# - Function reuse
# - dropna()
# - Conditional assignment using loc[]
#
# Input: Filtered DataFrame
# Output: Survey change and direction
# Dashboard Use: Identify increases, decreases or no change
# between NFHS-4 and NFHS-5.
# ------------------------------------------------------------

def calculate_change(df):

    # Reuse the survey comparison function
    table = compare_rounds(df)

    # Remove records where survey change cannot be calculated
    table = table.dropna(subset=["Change"]).copy()

    # Set the default direction
    table["Direction"] = "No Change"

    # Positive difference indicates an increase
    table.loc[table["Change"] > 0, "Direction"] = "Increase"

    # Negative difference indicates a decrease
    table.loc[table["Change"] < 0, "Direction"] = "Decrease"

    return table


# ============================================================
# END OF DAY 04
# Data loading, cleaning and analysis completed.
# NEXT SESSION: Data Visualization with Plotly
# ============================================================
