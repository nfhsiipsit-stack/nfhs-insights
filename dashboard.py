# ============================================================
# PROJECT: NFHS Insights
# COURSE: Python Data Analytics and Dashboard Development
# MODULE: dashboard.py
# ============================================================

# ============================================================
# DAY 07: INTERACTIVE DASHBOARD DEVELOPMENT WITH STREAMLIT
# ============================================================

# Import Streamlit, file path utilities and reusable project functions.
# Each module has a separate responsibility: configuration, data,
# charts or user interface components.


import streamlit as st
from pathlib import Path

from python_logic import (
    PROJECT_NAME,
    SURVEY_ROUNDS,
    INDICATOR_GROUP_MAP,
    get_indicator_names
)

from pandas_processing import (
    load_dashboard_data,
    filter_data,
    get_states,
    compare_rounds,
    compare_residence,
    calculate_change
)

from plotly_charts import (
    round_comparison_chart,
    trend_chart,
    residence_chart,
    state_ranking_chart,
    change_chart
)

from dashboard_components import (
    CATEGORY_COLORS,
    show_header,
    show_footer,
    show_category_panel,
    show_category_label,
    show_selected_category,
    show_category_heading,
    style_indicator_panel,
    show_indicator_card,
    show_chart_heading,
    show_data_table,
    download_excel,
    format_value,
    show_research_insight
)


# ------------------------------------------------------------
# 1. PAGE CONFIGURATION
# Concepts: st.set_page_config() and Path
# Dashboard Use: Set browser title, layout and load the existing CSS file.
# ------------------------------------------------------------

st.set_page_config(
    page_title=PROJECT_NAME,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# __file__ is the current Python file; parent is its folder.
# Load CSS from the same folder, regardless of the working directory.
st.html(Path(__file__).parent / "dashboard.css")


# ------------------------------------------------------------
# 2. LOAD DATA
# Concepts: Caching, lists and dictionary keys
# Dashboard Use: Load processed data and prepare filter options.
# ------------------------------------------------------------

# Cache processed data so widget changes do not reload Excel each time.
# The @ symbol applies a decorator to the function below.
@st.cache_data
def get_data():
    return load_dashboard_data()


df = get_data()

# Prepare state names and category names for selection widgets.
states = get_states(df)
categories = list(INDICATOR_GROUP_MAP.keys())

survey_rounds = SURVEY_ROUNDS
# Keep Total first so it remains the default residence selection.
residence_options = ["Total", "Urban", "Rural"]


# ------------------------------------------------------------
# 3. CATEGORY SELECTION AND RESET
# Concepts: Session state and callback functions
# Dashboard Use: Remember selected options and restore default filters.
# ------------------------------------------------------------

# Streamlit reruns the script when users interact with widgets.
# Session state remembers selections between reruns.
if "selected_category" not in st.session_state:
    st.session_state.selected_category = categories[0]


# Callback: called when a category button is clicked.
def select_category(category):
    st.session_state.selected_category = category


# Restore the original widget values using their unique keys.
def reset_filters():
    st.session_state.selected_category = categories[0]
    st.session_state.state_selection = "India"
    st.session_state.residence_selection = "Total"
    st.session_state.round_selection = "Both Rounds"
    st.session_state.analysis_selection = "Indicator Overview"
    st.session_state.chart_selection = "Bar Graph"


# ------------------------------------------------------------
# 4. HEADER AND NAVIGATION
# Concepts: Containers and segmented controls
# Dashboard Use: Display branding and switch between dashboard pages.
# ------------------------------------------------------------

show_header()

# A container groups related UI elements; its key also supports CSS styling.
with st.container(key="main_navigation"):

    page = st.segmented_control(
        "Navigation",
        ["Home", "About", "Research Insights"],
        default="Home",
        label_visibility="collapsed",
        key="navigation"
    )

# Use Home if no navigation option is selected.
if page is None:
    page = "Home"


# ------------------------------------------------------------
# 5. HOME PAGE
# Concepts: Columns, widgets and conditional statements
# Dashboard Use: Display filters, indicator cards and statistical analyses.
# ------------------------------------------------------------

if page == "Home":

    # Allocate more horizontal space to the main dashboard.
    left_panel, main_panel = st.columns([1, 4.2])

    # Category buttons

    with left_panel:

        show_category_panel()
        show_category_label()

        # enumerate() provides both the position and category name.
        for index, category in enumerate(categories):

            st.button(
                f"{index + 1}   {category}",
                key=f"category_{index}",
                width="stretch",
                on_click=select_category,
                # A trailing comma creates a one-item tuple for the callback.
                args=(category,)
            )

        show_selected_category(
            st.session_state.selected_category
        )

        st.divider()
        st.caption("SURVEY DATA")
        st.write("NFHS-4: 2015–16")
        st.write("NFHS-5: 2019–21")

    # Main dashboard

    with main_panel:

        # Filters

        c1, c2, c3, c4 = st.columns(
            [1.4, 1, 1.5, 0.65],
            vertical_alignment="bottom"
        )

        state = c1.selectbox(
            "Select State",
            ["India"] + states,
            key="state_selection"
        )

        location = c2.selectbox(
            "Select Residence",
            residence_options,
            key="residence_selection"
        )

        round_option = c3.selectbox(
            "Select NFHS Rounds",
            ["Both Rounds"] + survey_rounds,
            key="round_selection"
        )

        c4.button(
            "Reset",
            key="reset_filters",
            on_click=reset_filters,
            width="stretch"
        )

        # Convert the selected option into a list for Pandas isin().
        if round_option == "Both Rounds":
            rounds = survey_rounds
        else:
            rounds = [round_option]

        category = st.session_state.selected_category
        indicators = get_indicator_names(category)

        # Filter dataset

        # Filter to one geography, one residence and the selected rounds.
        selected_df = filter_data(
            df, rounds, [state], [location], indicators
        )

        # Exclude missing numeric estimates from charts, not from cards.
        valid_df = selected_df.dropna(subset=["Value"])

        # Indicator cards

        show_category_heading(category)

        with st.container(key="indicator_panel"):

            style_indicator_panel(CATEGORY_COLORS[category])

            # Move through indicators in groups of three (one row of cards).
            for start in range(0, len(indicators), 3):

                columns = st.columns(3)

                # zip() pairs each column with one indicator.
                # Slicing selects up to three indicators for this row.
                for column, indicator in zip(
                    columns, indicators[start:start + 3]
                ):

                    with column:
                        show_indicator_card(
                            selected_df, indicator, rounds
                        )

        if valid_df.empty:
            st.warning("No estimates are available.")

        st.caption("N/A means an unavailable or non-numeric estimate.")

        # Select analysis

        analysis = st.selectbox(
            "Select Analysis",
            [
                "Indicator Overview",
                "Urban–Rural Comparison",
                "State-wise Ranking",
                "Survey Change Analysis"
            ],
            key="analysis_selection"
        )

        # Analysis 1: Indicator overview

        if analysis == "Indicator Overview":

            # Create a comparison table with one row per indicator.
            table = compare_rounds(selected_df)

            # Use indicator names as the index to restore category order.
            # reindex() also retains indicators with unavailable estimates.
            table = table.set_index("Indicator")
            table = table.reindex(indicators)
            table = table.reset_index()

            # For a single round, omit the change and other round columns.
            if len(rounds) == 1:
                table = table[["Indicator"] + rounds]

            table = table.rename(
                columns={"Indicator": "Indicator Name"}
            )

            # Insert sequential serial numbers as the first column.
            table.insert(0, "Sr. No.", range(1, len(table) + 1))

            c1, c2 = st.columns([3, 1.2])

            with c1:

                chart_type = st.segmented_control(
                    "Display Format",
                    ["Bar Graph", "Trend Graph", "Tabular"],
                    default="Bar Graph",
                    label_visibility="collapsed",
                    key="chart_selection"
                )

            with c2:
                download_excel(table, "nfhs_indicator_results.xlsx")

            show_chart_heading(f"{category}: {state}")

            if chart_type == "Tabular":

                show_data_table(table)

                st.caption(
                    "Change is measured in percentage points or "
                    "rate differences per 1,000 live births."
                )

            elif chart_type == "Trend Graph":

                if len(rounds) != 2:

                    st.info("Select Both Rounds to view trends.")

                else:

                    # Count distinct available rounds for each indicator.
                    # A trend requires a numeric estimate in both rounds.
                    counts = valid_df.groupby("Indicator")["Round"].nunique()
                    # Keep the index (indicator names) where the count is two.
                    complete = counts[counts == 2].index

                    trend_df = valid_df[
                        valid_df["Indicator"].isin(complete)
                    ]

                    if trend_df.empty:
                        st.info("Comparable trend data is unavailable.")
                    else:
                        st.plotly_chart(trend_chart(trend_df))

            else:

                if valid_df.empty:
                    st.info("Chart data is unavailable.")
                else:
                    st.plotly_chart(
                        round_comparison_chart(valid_df)
                    )

        # Analysis 2: Urban-Rural comparison

        elif analysis == "Urban–Rural Comparison":

            selected_round = st.selectbox(
                "Survey Round for Comparison",
                rounds
            )

            data = filter_data(
                df,
                [selected_round],
                [state],
                ["Urban", "Rural"],
                indicators
            )

            # Remove unavailable estimates before plotting or ranking.
            data = data.dropna(subset=["Value"])

            show_chart_heading(f"Urban–Rural Comparison: {state}")

            if data.empty:

                st.info("Urban and Rural estimates are unavailable.")

            else:

                st.plotly_chart(residence_chart(data))

                table = compare_residence(data)

                show_data_table(table)

                download_excel(table, "nfhs_urban_rural.xlsx")

            st.caption(
                "Gap = Urban minus Rural. This analysis uses "
                "both residence categories regardless of the main filter."
            )

        # Analysis 3: State-wise ranking

        elif analysis == "State-wise Ranking":

            c1, c2, c3 = st.columns(3)

            indicator = c1.selectbox(
                "Select Indicator",
                indicators
            )

            selected_round = c2.selectbox(
                "Select Survey Round",
                rounds
            )

            limit = c3.selectbox(
                "Display",
                ["All States/UTs", "Highest 10", "Lowest 10"]
            )

            data = filter_data(
                df,
                [selected_round],
                states,
                [location],
                [indicator]
            )

            # Remove unavailable estimates before plotting or ranking.
            data = data.dropna(subset=["Value"])

            # nlargest() and nsmallest() select the highest or lowest values.
            if limit == "Highest 10":
                data = data.nlargest(10, "Value")

            elif limit == "Lowest 10":
                data = data.nsmallest(10, "Value")

            show_chart_heading(f"State-wise Ranking: {indicator}")

            if data.empty:

                st.info("State-wise estimates are unavailable.")

            else:

                st.plotly_chart(
                    state_ranking_chart(data, indicator)
                )

                columns = [
                    "States/UTs", "Round", "Location",
                    "Indicator", "Value", "Unit"
                ]

                download_excel(
                    data[columns],
                    "nfhs_state_ranking.xlsx"
                )

            st.caption(
                "India is excluded. Rankings include all available "
                "States/UTs regardless of the selected state. "
                "Higher values do not always mean better outcomes."
            )

        # Analysis 4: Survey change

        elif analysis == "Survey Change Analysis":

            data = filter_data(
                df,
                survey_rounds,
                [state],
                [location],
                indicators
            )

            # Compare both rounds, even when the main filter selects only one.
            table = calculate_change(data)

            # Mortality is a rate; other selected indicators are percentages.
            # Differences between percentages are measured in percentage points.
            if category == "Child Mortality":

                table["Change Unit"] = (
                    "Rate difference per 1,000 live births"
                )

            else:

                table["Change Unit"] = "Percentage points"

            show_chart_heading(f"Survey Change Analysis: {state}")

            if table.empty:

                st.info("Comparable estimates are unavailable.")

            else:

                st.plotly_chart(change_chart(table))

                show_data_table(table)

                download_excel(table, "nfhs_survey_change.xlsx")

            st.caption(
                "Change = NFHS-5 minus NFHS-4. Both rounds are "
                "used regardless of the main round filter. "
                "These differences are not tests of statistical significance."
            )


# ------------------------------------------------------------
# 6. ABOUT PAGE
# Concepts: Headers, Markdown and metrics
# Dashboard Use: Explain the project, methodology and technology stack.
# ------------------------------------------------------------

elif page == "About":

    st.header("About NFHS Insights")

    st.write("""
    NFHS Insights is an educational interactive dashboard
    for Health and Social Science Analytics.
    """)

    st.subheader("Project Objective")

    st.write("""
    To understand geographical variations, Urban–Rural
    disparities and changes in selected health indicators
    between NFHS-4 and NFHS-5.
    """)

    st.subheader("Data Cleaning Methodology")

    st.markdown("""
    1. Load the Excel dataset.
    2. Clean column names.
    3. Fill missing identification values.
    4. Standardize survey and residence labels.
    5. Identify missing-value markers.
    6. Reshape the dataset into long format.
    7. Convert indicator values into numbers.
    8. Validate duplicate records.
    9. Apply filters and create visualizations.
    """)

    st.subheader("Technology Stack")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Language", "Python")
    c2.metric("Analysis", "Pandas")
    c3.metric("Charts", "Plotly")
    c4.metric("Frontend", "Streamlit")

    st.info("Educational project — not the official NFHS portal.")


# ------------------------------------------------------------
# 7. RESEARCH INSIGHTS PAGE
# Concepts: Filtering, max(), min(), loc[] and join()
# Dashboard Use: Calculate descriptive geographical differences from survey data.
# ------------------------------------------------------------

elif page == "Research Insights":

    st.header("Research Insights")

    st.subheader("Research Questions")

    st.markdown("""
    - How have health indicators changed across survey rounds?
    - What differences exist between Urban and Rural populations?
    - Which States/UTs report high or low indicator values?
    - Which geographical disparities require further investigation?
    """)

    c1, c2, c3, c4 = st.columns(4)

    category = c1.selectbox(
        "Indicator Category",
        categories
    )

    indicator = c2.selectbox(
        "Indicator",
        get_indicator_names(category)
    )

    selected_round = c3.selectbox(
        "Survey Round",
        ["NFHS-5", "NFHS-4"]
    )

    location = c4.selectbox(
        "Residence",
        residence_options
    )

    data = filter_data(
        df,
        [selected_round],
        states,
        [location],
        [indicator]
    )

    data = data.dropna(subset=["Value"])

    if data.empty:

        st.info("No estimates are available.")

    else:

        # Find the highest and lowest available State/UT estimates.
        highest = data["Value"].max()
        lowest = data["Value"].min()

        # The geographical range is the maximum minus the minimum.
        gap = highest - lowest
        unit = data["Unit"].iloc[0]

        # Select all matching state names, including tied estimates.
        highest_states = data.loc[
            data["Value"] == highest, "States/UTs"
        ].tolist()

        lowest_states = data.loc[
            data["Value"] == lowest, "States/UTs"
        ].tolist()

        # join() combines the names into a comma-separated string.
        highest_names = ", ".join(highest_states)
        lowest_names = ", ".join(lowest_states)

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Highest Reported Value",
            format_value(highest, unit)
        )

        c1.caption(highest_names)

        c2.metric(
            "Lowest Reported Value",
            format_value(lowest, unit)
        )

        c2.caption(lowest_names)

        c3.metric("Geographical Range", f"{gap:.2f}")

        if unit == "%":
            c3.caption("Percentage points")
        else:
            c3.caption("Rate difference per 1,000 live births")

        # Display a predefined descriptive summary; no AI service is used.
        show_research_insight(
            indicator,
            highest_names,
            lowest_names,
            data,
            selected_round
        )

    st.subheader("Policy Interpretation")

    st.write("""
    Geographical disparities may help identify areas
    requiring further investigation and policy attention.

    Interpretation must consider survey definitions,
    population coverage, sampling uncertainty and
    geographical comparability.
    """)


# ------------------------------------------------------------
# 8. FOOTER
# Concepts: Function reuse
# Dashboard Use: Display the common dashboard footer.
# ------------------------------------------------------------

show_footer()

# ============================================================
# END OF DAY 07
# Main dashboard application completed.
# NEXT SESSION: Testing and Deployment
# ============================================================
