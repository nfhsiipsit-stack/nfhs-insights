
# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: dashboard_components.py
# ============================================================


# ============================================================
# DAY 06: DASHBOARD COMPONENTS AND USER INTERFACE
# ============================================================


# ------------------------------------------------------------
# 1. IMPORT REQUIRED MODULES
# Python Concepts:
# - Modules and Imports
# - Built-in and external libraries
#
# Streamlit: Create dashboard components.
# Pandas: Process and format data.
# escape(): Safely display text inside HTML.
# BytesIO: Store Excel file data temporarily in memory.
#
# Dashboard Use: Create reusable user interface components.
# ------------------------------------------------------------

import streamlit as st
import pandas as pd

from html import escape
from io import BytesIO


# ------------------------------------------------------------
# 2. INDICATOR ICONS AND CATEGORY COLOURS
# Python Concept: Dictionary
# Key: Indicator or category name
# Value: Icon or hexadecimal colour code
#
# Purpose: Maintain consistent visual appearance.
# Dashboard Use: Indicator cards and category panels.
# ------------------------------------------------------------

INDICATOR_ICONS = {
    "Electricity": "💡",
    "Improved Drinking Water": "🚰",
    "Improved Sanitation": "🚻",
    "Clean Cooking Fuel": "🔥",
    "Iodized Salt": "🧂",
    "Health Insurance": "🛡️",
    "Neonatal Mortality Rate": "👶",
    "Infant Mortality Rate": "🏥",
    "Under-five Mortality Rate": "🩺",
    "Full Vaccination": "💉",
    "Stunting": "📏",
    "Wasting": "⚖️",
    "Severe Wasting": "🩺",
    "Underweight": "⚖️",
    "Overweight": "🍎"
}


CATEGORY_ICONS = {
    "Household Characteristics": "🏠",
    "Child Mortality": "👶",
    "Child Vaccination": "💉",
    "Child Nutrition": "🍎"
}


CATEGORY_COLORS = {
    "Household Characteristics": "#D2EBFA",
    "Child Mortality": "#FFE5E5",
    "Child Vaccination": "#FFF5CC",
    "Child Nutrition": "#DCF5E5"
}


# ------------------------------------------------------------
# 3. FORMAT INDICATOR VALUES
# Python Concepts:
# - Function
# - if condition
# - f-string
# - Numeric formatting
# - Return statement
#
# Pandas Concept: isna()
#
# Input: Indicator value and measurement unit
# Output: Formatted text
# Dashboard Use: Display values in indicator cards.
# ------------------------------------------------------------

def format_value(value, unit):

    # Display N/A when the indicator value is missing
    if pd.isna(value):
        return "N/A"

    # Display percentage values with two decimal places
    if unit == "%":
        return f"{value:.2f}%"

    # Format other numeric values with two decimal places
    return f"{value:.2f}"


# ------------------------------------------------------------
# 4. RETRIEVE AN INDICATOR VALUE
# Pandas Concepts:
# - Boolean filtering
# - Multiple conditions using &
# - empty property
# - iloc[]
#
# Input: DataFrame, indicator name and survey round
# Output: Indicator value or None
# Dashboard Use: Retrieve NFHS-4 and NFHS-5 estimates.
# ------------------------------------------------------------

def get_indicator_value(data, indicator, survey_round):

    # Select records matching both conditions
    row = data[
        (data["Indicator"] == indicator)
        & (data["Round"] == survey_round)
    ]

    # Return None when no matching record exists
    if row.empty:
        return None

    # Retrieve the first matching indicator value
    return row["Value"].iloc[0]


# ------------------------------------------------------------
# 5. DISPLAY DASHBOARD HEADER
# Python Concept: Multiline string
# Streamlit Concept: st.html()
# HTML Concepts:
# - div element
# - class attribute
# - Nested HTML elements
#
# Purpose: Create the dashboard branding section.
# Dashboard Use: Display title, subtitle and survey years.
# ------------------------------------------------------------

def show_header():

    # Render the header using HTML
    # CSS classes control the appearance of each element

    st.html("""
    <div class="nfhs-header">

        <div class="header-left">
            <div class="header-icon">📊</div>
            <div class="header-label">
                HEALTH & SOCIAL SCIENCE
            </div>
        </div>

        <div class="header-center">
            <div class="header-title">
                NATIONAL FAMILY HEALTH SURVEY
            </div>
            <div class="header-subtitle">
                NFHS Insights — Interactive Analytics Dashboard
            </div>
            <div class="header-label">
                NFHS-4 (2015–16) & NFHS-5 (2019–21)
            </div>
        </div>

        <div class="header-right">
            <div class="header-icon">👨‍👩‍👧‍👦</div>
            <div class="header-label">
                EDUCATIONAL PROJECT
            </div>
        </div>

    </div>
    """)


# ------------------------------------------------------------
# 6. DISPLAY CATEGORY PANEL
# Streamlit Concept: st.html()
# Purpose: Create the category navigation section.
# Dashboard Use: Organize indicator selection options.
# ------------------------------------------------------------

def show_category_panel():

    # Display the sidebar title
    st.html("""
        <div class="sidebar-title">
            Statewise Analysis
        </div>
    """)


def show_category_label():

    # Display the indicator categories heading
    st.html("""
        <div class="sidebar-heading">
            INDICATOR CATEGORIES
        </div>
    """)


# ------------------------------------------------------------
# 7. DISPLAY SELECTED CATEGORY
# Python Concepts:
# - Function parameter
# - f-string
# - escape()
#
# HTML Concepts:
# - br: Line break
# - strong: Important text, normally displayed in bold
#
# Input: Selected category name
# Dashboard Use: Highlight the currently selected category.
# ------------------------------------------------------------

def show_selected_category(category):

    # Insert the category name dynamically into HTML
    # escape() prevents text from being interpreted as HTML

    st.html(f"""
        <div class="selected-category">
            Selected Category:<br>
            <strong>{escape(category)}</strong>
        </div>
    """)


# ------------------------------------------------------------
# 8. DISPLAY CATEGORY HEADING
# Python Concepts:
# - Dictionary get() method
# - Default values
# - f-string
#
# Input: Selected category name
# Dashboard Use: Display category icon, colour and heading.
# ------------------------------------------------------------

def show_category_heading(category):

    # Retrieve the category icon
    # Use a default icon if the category is not found
    icon = CATEGORY_ICONS.get(category, "📊")

    # Retrieve the category background colour
    # Use a default colour if the category is not found
    color = CATEGORY_COLORS.get(category, "#D2EBFA")

    # Display the category heading with its icon and colour
    st.html(f"""
        <div class="category-heading"
             style="background-color:{color}">

            <span class="category-heading-icon">
                {icon}
            </span>

            {escape(category)}

        </div>
    """)


# ------------------------------------------------------------
# 9. STYLE INDICATOR PANEL
# Python Concept: f-string
# CSS Concepts:
# - Class selector
# - Background colour
# - Padding
# - Border radius
#
# Input: Category background colour
# Dashboard Use: Apply category-specific panel styling.
# ------------------------------------------------------------

def style_indicator_panel(category_color):

    # Apply CSS to the indicator panel
    # Double curly braces are required for literal CSS
    # braces inside a Python f-string

    st.html(f"""
        <style>
        .st-key-indicator_panel {{
            background-color: {category_color};
            padding: 18px;
            border-radius: 0 0 14px 14px;
        }}
        </style>
    """)


# ------------------------------------------------------------
# 10. DISPLAY INDICATOR CARDS
# Python Concepts:
# - Functions
# - Dictionary get()
# - if and else conditions
# - For loop
# - String concatenation
# - f-string formatting
# - Arithmetic operators
#
# Pandas Concepts:
# - Boolean filtering
# - empty property
# - iloc[]
# - notna()
#
# Input: Filtered data, indicator name and survey rounds
# Output: Rendered indicator card
# Dashboard Use: Display survey estimates, units and changes.
# ------------------------------------------------------------

def show_indicator_card(data, indicator, rounds):

    # --------------------------------------------------------
    # 10.1 Retrieve the indicator icon
    # --------------------------------------------------------

    icon = INDICATOR_ICONS.get(indicator, "📊")


    # --------------------------------------------------------
    # 10.2 Retrieve the indicator measurement unit
    # --------------------------------------------------------

    # Select records for the current indicator
    row = data[data["Indicator"] == indicator]

    # Start with an empty measurement unit
    unit = ""

    # Retrieve the unit when matching records are available
    if not row.empty:
        unit = row["Unit"].iloc[0]


    # --------------------------------------------------------
    # 10.3 Retrieve NFHS-4 and NFHS-5 estimates
    # Reuse the get_indicator_value() function.
    # --------------------------------------------------------

    value4 = get_indicator_value(
        data, indicator, "NFHS-4"
    )

    value5 = get_indicator_value(
        data, indicator, "NFHS-5"
    )


    # --------------------------------------------------------
    # 10.4 Prepare HTML for selected survey values
    # Start with an empty string and build HTML using a loop.
    # --------------------------------------------------------

    values_html = ""

    for survey_round in rounds:

        # Select the correct value and CSS class
        if survey_round == "NFHS-4":

            value = value4
            css_class = "nfhs4"

        else:

            value = value5
            css_class = "nfhs5"

        # Format the numeric value for display
        display_value = format_value(value, unit)

        # Add a divider between survey values
        # An empty string evaluates to False
        if values_html:

            values_html += '<div class="value-divider"></div>'

        # Add the survey label and formatted value
        values_html += f"""
            <div class="round-value {css_class}">

                <div class="round-label">
                    {survey_round}
                </div>

                <div class="round-number">
                    {display_value}
                </div>

            </div>
        """


    # --------------------------------------------------------
    # 10.5 Calculate the change between survey rounds
    #
    # Change = NFHS-5 value - NFHS-4 value
    #
    # Calculate change only when both rounds are selected
    # and both indicator values are available.
    # --------------------------------------------------------

    change_html = ""

    if len(rounds) == 2:

        # Check that neither survey value is missing
        if pd.notna(value4) and pd.notna(value5):

            # Calculate the absolute difference
            difference = value5 - value4

            # Select the appropriate measurement unit
            if unit == "%":

                change_unit = "percentage points"

            else:

                change_unit = "per 1,000 live births"

            # Format the difference with its sign
            # +.2f displays a sign and two decimal places
            change_html = f"""
                <div class="indicator-change">
                    Change: {difference:+.2f} {change_unit}
                </div>
            """


    # --------------------------------------------------------
    # 10.6 Prepare the measurement unit label
    #
    # Percentage values already include the % symbol.
    # Other measurement units are displayed separately.
    # --------------------------------------------------------

    unit_html = ""

    if unit != "%" and unit:

        unit_html = f"""
            <div class="indicator-unit">
                {escape(unit)}
            </div>
        """


    # --------------------------------------------------------
    # 10.7 Display the complete indicator card
    #
    # Combine the indicator icon, name, survey values,
    # calculated change and measurement unit.
    # --------------------------------------------------------

    st.html(f"""
        <div class="indicator-card">

            <div class="indicator-header">

                <div class="indicator-icon">
                    {icon}
                </div>

                <div class="indicator-name">
                    {escape(indicator)}
                </div>

            </div>

            <div class="indicator-values">
                {values_html}
            </div>

            {change_html}

            {unit_html}

        </div>
    """)


# ------------------------------------------------------------
# 11. DISPLAY CHART HEADING
# Python Concept: Function reuse and f-string
# Streamlit Concept: st.html()
#
# Input: Chart title
# Dashboard Use: Maintain consistent chart headings.
# ------------------------------------------------------------

def show_chart_heading(title):

    st.html(f"""
        <div class="chart-heading">
            {escape(title)}
        </div>
    """)


# ------------------------------------------------------------
# 12. DISPLAY STYLED DATA TABLE
# HTML Concept: Container element
# Streamlit Concept: st.html()
#
# Input: Prepared HTML table
# Dashboard Use: Apply custom styling to data tables.
# ------------------------------------------------------------

def show_table(table_html):

    # Place the generated table inside a styled container
    st.html(f"""
        <div class="table-wrapper">
            {table_html}
        </div>
    """)


# ------------------------------------------------------------
# 13. CONVERT DATAFRAME INTO HTML TABLE
# Pandas Concept: to_html()
#
# Input: Pandas DataFrame
# Output: Rendered HTML table
# Dashboard Use: Display survey results in tabular format.
# ------------------------------------------------------------

def show_data_table(data):

    # Convert the DataFrame into an HTML table
    table_html = data.to_html(

        # Do not display the DataFrame index
        index=False,

        # Apply the custom CSS class
        classes="nfhs-table",

        # Remove the default HTML table border
        border=0,

        # Safely display special HTML characters
        escape=True,

        # Display N/A for missing values
        na_rep="N/A",

        # Display floating-point values with two decimals
        float_format="{:.2f}".format
    )

    # Display the generated HTML table
    show_table(table_html)


# ------------------------------------------------------------
# 14. CREATE EXCEL EXPORT FILE
# Python Concepts:
# - BytesIO
# - with statement
# - Nested for loop
# - len(), min() and max()
#
# Pandas Concepts:
# - ExcelWriter
# - to_excel()
#
# OpenPyXL Concepts:
# - Worksheet
# - Freeze panes
# - Auto filter
# - Column width
#
# Input: DataFrame containing selected results
# Output: Excel file as bytes
# Dashboard Use: Export survey results for further analysis.
# ------------------------------------------------------------

def create_excel(data):

    # Create a temporary binary file in memory
    # No physical Excel file is required on the server
    output = BytesIO()

    # Create an Excel writer using the openpyxl engine
    # The with statement closes the writer automatically

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        # Write the DataFrame into an Excel worksheet
        data.to_excel(
            writer,
            index=False,
            sheet_name="NFHS Results"
        )

        # Access the created worksheet
        worksheet = writer.sheets["NFHS Results"]

        # Freeze the first row containing column headings
        worksheet.freeze_panes = "A2"

        # Enable Excel filters for the data range
        worksheet.auto_filter.ref = worksheet.dimensions


        # ----------------------------------------------------
        # Automatically adjust Excel column widths
        # ----------------------------------------------------

        # Process each worksheet column
        for column in worksheet.columns:

            # Store the maximum text length in the column
            length = 0

            # Process each cell in the current column
            for cell in column:

                # Ignore empty cells
                if cell.value is not None:

                    # Find the longest cell value
                    length = max(
                        length,
                        len(str(cell.value))
                    )

            # Retrieve the Excel column letter
            # Examples: A, B, C and D
            letter = column[0].column_letter

            # Add extra space for readability
            # Limit the maximum column width to 55
            worksheet.column_dimensions[letter].width = min(
                length + 4, 55
            )

    # Return the completed Excel file as bytes
    return output.getvalue()


# ------------------------------------------------------------
# 15. DISPLAY EXCEL DOWNLOAD BUTTON
# Streamlit Concept: st.download_button()
#
# Input: DataFrame and download filename
# Dashboard Use: Allow users to download selected results.
# ------------------------------------------------------------

def download_excel(data, filename):

    st.download_button(

        # Text displayed on the download button
        label="Export to Excel",

        # Generate the Excel file in memory
        data=create_excel(data),

        # Set the downloaded file name
        file_name=filename,

        # Identify the file as an Excel workbook
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",

        # Use the available container width
        width="stretch",

        # Assign a unique identifier to the button
        key=filename
    )


# ------------------------------------------------------------
# 16. DISPLAY RESEARCH INSIGHTS
# Python Concepts:
# - Function parameters
# - f-string
# - len()
# - escape()
#
# Purpose: Present a descriptive summary of survey results.
#
# Input:
# - Selected indicator
# - State/UT names with the highest estimate
# - State/UT names with the lowest estimate
# - DataFrame containing available estimates
# - Selected survey round
#
# Dashboard Use: Display descriptive research findings.
#
# Note:
# This is a predefined, data-driven summary.
# It does not use Artificial Intelligence or an external API.
# ------------------------------------------------------------

def show_research_insight(
    insight_indicator,
    highest_states,
    lowest_states,
    insight_df,
    insight_round
):

    # Display the supplied highest and lowest estimates
    # and the number of available State/UT records

    st.html(f"""
        <div class="research-insight">

            <div class="insight-title">
                Key Findings
            </div>

            For {escape(insight_indicator)},
            {escape(highest_states)} recorded the
            highest available estimate, while
            {escape(lowest_states)} recorded the
            lowest available estimate.

            <br><br>

            These observations are based on
            {len(insight_df)} available State/UT
            estimates for {escape(insight_round)}.

        </div>
    """)


# ------------------------------------------------------------
# 17. DISPLAY DASHBOARD FOOTER
# Streamlit Concept: st.html()
# HTML Concept: Multiline content
#
# Purpose: Display project and technology information.
# Dashboard Use: Provide a consistent dashboard footer.
# ------------------------------------------------------------

def show_footer():

    st.html("""
        <div class="nfhs-footer">

            NFHS Insights |
            Health & Social Science Analytics

            <br>

            Educational Project |
            Python · Pandas · Plotly · Streamlit

        </div>
    """)


# ============================================================
# END OF DAY 06
# Reusable dashboard components completed.
# NEXT SESSION: Main Dashboard Application with Streamlit
# ============================================================
