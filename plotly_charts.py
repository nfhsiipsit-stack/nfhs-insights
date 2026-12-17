
# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: plotly_charts.py
# ============================================================


# ============================================================
# DAY 05: DATA VISUALIZATION WITH PLOTLY
# ============================================================


# ------------------------------------------------------------
# 1. IMPORT REQUIRED MODULES
# Python Concept: Modules, Imports and Aliases
# Plotly Concept: Plotly Express
# Purpose: Create interactive charts using processed data.
# Dashboard Use: Visualize NFHS survey indicators.
# ------------------------------------------------------------

import plotly.express as px

from python_logic import SURVEY_ROUNDS


# ------------------------------------------------------------
# 2. CHART COLOUR CONFIGURATION
# Python Concept: Dictionary
# Key: Survey round or residence type
# Value: Hexadecimal colour code
# Purpose: Maintain consistent colours across charts.
# Dashboard Use: Visually distinguish survey rounds
# and residence types.
# ------------------------------------------------------------

ROUND_COLORS = {
    "NFHS-4": "#70DDD0",
    "NFHS-5": "#1296AE"
}

LOCATION_COLORS = {
    "Urban": "#236BC0",
    "Rural": "#0D9488"
}


# ------------------------------------------------------------
# 3. COMMON CHART STYLING
# Python Concepts:
# - Function
# - Function parameters
# - Default parameter value
# - Return statement
#
# Plotly Concepts:
# - Figure object
# - update_layout()
# - update_xaxes()
# - update_yaxes()
#
# Input: Plotly figure and optional chart height
# Output: Styled Plotly figure
# Dashboard Use: Maintain a consistent chart appearance.
# ------------------------------------------------------------

def style_chart(fig, height=440):

    # Configure the overall appearance of the chart
    fig.update_layout(

        # Use Plotly's built-in white theme
        template="plotly_white",

        # Set chart height in pixels
        height=height,

        # Set background colour of the entire figure
        paper_bgcolor="#DFF5FA",

        # Set background colour of the plotting area
        plot_bgcolor="#DFF5FA",

        # Set the default text colour
        font_color="#173C68",

        # Remove the legend title
        legend_title_text="",

        # Display the legend horizontally
        legend_orientation="h"
    )

    # Set the grid line colour for both axes
    fig.update_xaxes(gridcolor="#B9DCE5")

    fig.update_yaxes(gridcolor="#B9DCE5")

    # Return the styled chart
    return fig


# ------------------------------------------------------------
# 4. NFHS ROUND COMPARISON CHART
# Pandas Concepts:
# - dropna()
# - empty property
# - iloc[]
#
# Plotly Concepts:
# - px.bar()
# - X-axis and Y-axis
# - Grouped bar chart
# - Data labels
# - Colour mapping
# - Category ordering
#
# Input: Filtered DataFrame
# Output: Grouped bar chart
# Dashboard Use: Compare NFHS-4 and NFHS-5 estimates
# for selected indicators.
# ------------------------------------------------------------

def round_comparison_chart(df):

    # Remove records with missing indicator values
    data = df.dropna(subset=["Value"])

    # Create a grouped bar chart
    fig = px.bar(

        # DataFrame containing chart data
        data,

        # Display indicator names on the horizontal axis
        x="Indicator",

        # Display indicator values on the vertical axis
        y="Value",

        # Use different colours for survey rounds
        color="Round",

        # Display survey bars side by side
        barmode="group",

        # Display values with two decimal places
        text_auto=".2f",

        # Apply predefined survey colours
        color_discrete_map=ROUND_COLORS,

        # Display NFHS-4 before NFHS-5
        category_orders={"Round": SURVEY_ROUNDS}
    )

    # Check whether the DataFrame contains any records
    if not data.empty:

        # Retrieve the first indicator's measurement unit
        # and use it as the Y-axis title
        fig.update_yaxes(title=data["Unit"].iloc[0])

    # Apply common styling and return the chart
    return style_chart(fig)


# ------------------------------------------------------------
# 5. OVERVIEW CHART
# Python Concept: Function Reuse
# Purpose: Reuse an existing chart function instead of
# writing the same code again.
#
# Input: Filtered DataFrame
# Output: Grouped bar chart
# Dashboard Use: Display an overview of survey estimates.
# ------------------------------------------------------------

def overview_chart(df):

    # Call the existing survey comparison function
    return round_comparison_chart(df)


# ------------------------------------------------------------
# 6. SURVEY TREND CHART
# Pandas Concepts:
# - dropna()
# - sort_values()
#
# Plotly Concepts:
# - px.line()
# - Line chart
# - Markers
# - Multiple data series
#
# Input: Filtered DataFrame
# Output: Line chart
# Dashboard Use: Visualize changes in indicator values
# between NFHS-4 and NFHS-5.
# ------------------------------------------------------------

def trend_chart(df):

    # Remove records with missing indicator values
    data = df.dropna(subset=["Value"])

    # Arrange records by indicator and survey round
    data = data.sort_values(["Indicator", "Round"])

    # Create a line chart
    fig = px.line(

        # DataFrame containing chart data
        data,

        # Display survey rounds on the horizontal axis
        x="Round",

        # Display indicator values on the vertical axis
        y="Value",

        # Create a separate coloured line for each indicator
        color="Indicator",

        # Display markers at individual data points
        markers=True,

        # Maintain the correct survey round order
        category_orders={"Round": SURVEY_ROUNDS}
    )

    # Set the Y-axis title when data is available
    if not data.empty:

        fig.update_yaxes(title=data["Unit"].iloc[0])

    # Apply common styling and return the chart
    return style_chart(fig)


# ------------------------------------------------------------
# 7. URBAN-RURAL COMPARISON CHART
# Pandas Concepts:
# - dropna()
# - isin()
# - Boolean filtering
#
# Plotly Concepts:
# - Horizontal bar chart
# - Grouped bars
# - Colour mapping
# - Axis configuration
#
# Input: Filtered DataFrame
# Output: Horizontal grouped bar chart
# Dashboard Use: Compare Urban and Rural survey estimates.
# ------------------------------------------------------------

def residence_chart(df):

    # Remove records with missing indicator values
    data = df.dropna(subset=["Value"])

    # Keep only Urban and Rural records
    # Exclude Total residence records
    data = data[data["Location"].isin(["Urban", "Rural"])]

    # Create a horizontal grouped bar chart
    fig = px.bar(

        data,

        # Display numeric values on the horizontal axis
        x="Value",

        # Display indicator names on the vertical axis
        y="Indicator",

        # Use different colours for Urban and Rural
        color="Location",

        # Set horizontal bar orientation
        orientation="h",

        # Display Urban and Rural bars side by side
        barmode="group",

        # Display values with two decimal places
        text_auto=".2f",

        # Apply predefined residence colours
        color_discrete_map=LOCATION_COLORS
    )

    # Set the X-axis title using the measurement unit
    if not data.empty:

        fig.update_xaxes(title=data["Unit"].iloc[0])

    # Apply common styling and return the chart
    return style_chart(fig)


# ------------------------------------------------------------
# 8. STATE-WISE RANKING CHART
# Python Concepts:
# - Function parameters
# - len()
# - max()
# - Arithmetic operators
#
# Pandas Concepts:
# - Boolean filtering
# - Comparison operators
# - sort_values()
#
# Plotly Concepts:
# - Horizontal bar chart
# - Dynamic chart height
#
# Input: Filtered DataFrame and selected indicator name
# Output: State-wise ranking chart
# Dashboard Use: Compare indicator values across States/UTs.
# ------------------------------------------------------------

def state_ranking_chart(df, indicator):

    # Remove records with missing indicator values
    data = df.dropna(subset=["Value"])

    # Exclude India because it is a national-level record
    data = data[data["States/UTs"] != "India"]

    # Keep records for the selected indicator
    data = data[data["Indicator"] == indicator]

    # Sort records from the lowest to the highest value
    data = data.sort_values("Value")

    # Create a horizontal bar chart
    fig = px.bar(

        data,

        # Display indicator values on the horizontal axis
        x="Value",

        # Display State/UT names on the vertical axis
        y="States/UTs",

        # Set horizontal bar orientation
        orientation="h",

        # Display values with two decimal places
        text_auto=".2f",

        # Use a single colour for all bars
        color_discrete_sequence=["#1296AE"]
    )

    # Set the X-axis title using the measurement unit
    if not data.empty:

        fig.update_xaxes(title=data["Unit"].iloc[0])

    # Calculate chart height according to the number of records
    #
    # len(data): Number of records
    # 28: Approximate height allocated to each bar
    # 100: Additional space for chart elements
    # 400: Minimum chart height in pixels
    #
    # max() selects the larger of the two values

    height = max(400, len(data) * 28 + 100)

    # Apply common styling with the calculated chart height
    return style_chart(fig, height)


# ------------------------------------------------------------
# 9. SURVEY CHANGE ANALYSIS CHART
# Pandas Concepts:
# - dropna()
# - sort_values()
#
# Plotly Concepts:
# - Horizontal bar chart
# - Conditional colour mapping
# - Signed numeric labels
# - Reference line
#
# Input: DataFrame containing survey change,
# direction and change measurement unit
#
# Output: Survey change bar chart
# Dashboard Use: Visualize increases, decreases
# and unchanged indicator values between survey rounds.
# ------------------------------------------------------------

def change_chart(df):

    # Remove records where survey change is unavailable
    data = df.dropna(subset=["Change"])

    # Sort records according to the calculated change
    data = data.sort_values("Change")

    # Create a horizontal bar chart
    fig = px.bar(

        data,

        # Display the calculated change on the horizontal axis
        x="Change",

        # Display indicator names on the vertical axis
        y="Indicator",

        # Set horizontal bar orientation
        orientation="h",

        # Assign colours according to the direction of change
        color="Direction",

        # Display positive and negative signs
        # with two decimal places
        text_auto="+.2f",

        # Define colours for different change directions
        color_discrete_map={
            "Increase": "#236BC0",
            "Decrease": "#E59B45",
            "No Change": "#94A3B8"
        }
    )

    # Set the X-axis title using the change measurement unit
    if not data.empty:

        fig.update_xaxes(title=data["Change Unit"].iloc[0])

    # Add a vertical reference line at zero
    # Negative changes appear on the left
    # Positive changes appear on the right
    fig.add_vline(x=0)

    # Apply common styling and return the chart
    return style_chart(fig)


# ============================================================
# END OF DAY 05
# Interactive data visualization completed.
# NEXT SESSION: Dashboard Development with Streamlit
# ============================================================
