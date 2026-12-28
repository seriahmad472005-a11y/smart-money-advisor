import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Smart Money",
    page_icon="💰",
    layout="wide"
)

# =====================================
# DESIGN AND COLORS
# =====================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #350819;
}

/* Main Text */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label {
    color: white !important;
}

/* Input Fields */

.stNumberInput input {
    background-color: white !important;
    color: #350819 !important;
    border-radius: 10px;
    border: 2px solid #D9A1B4;
}

/* Input Labels */

.stNumberInput label {
    color: white !important;
    font-weight: bold;
}

/* Buttons */

.stButton > button {
    background-color: #873653;
    color: white !important;
    border: 2px solid #E6BDCC;
    border-radius: 12px;
    padding: 12px;
    font-weight: bold;
    width: 100%;
}

.stButton > button:hover {
    background-color: #A64D70;
    color: white !important;
}

/* Financial Result Cards */

[data-testid="stMetric"] {
    background-color: #65213B !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #D9A1B4;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: white !important;
}

/* FIX THE TWO WHITE RECTANGLES */

/* Success, Info and Warning Boxes */

div[data-testid="stAlert"] {
    background-color: #65213B !important;
    background: #65213B !important;
    border: 1px solid #D9A1B4 !important;
    border-radius: 12px !important;
}

/* Alert Inner Background */

div[data-testid="stAlert"] > div {
    background-color: #65213B !important;
    background: #65213B !important;
}

/* Alert Text */

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
    color: white !important;
}

/* Alert Icons */

div[data-testid="stAlert"] svg {
    color: white !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #280514;
}

/* Divider */

hr {
    border-color: #B87590;
}

/* Progress Bar */

.stProgress > div > div > div {
    background-color: #E5A0B9;
}

/* Dataframe */

[data-testid="stDataFrame"] {
    border: 1px solid #D9A1B4;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# FUNCTIONS
# =====================================

def calculate_total(expenses):

    total = 0

    for expense in expenses:
        total += expense

    return total


def calculate_remaining(salary, expenses):

    remaining = salary - expenses

    return remaining


# =====================================
# SESSION STATE
# =====================================

if "started" not in st.session_state:

    st.session_state.started = False


# =====================================
# WELCOME PAGE
# =====================================

if not st.session_state.started:

    st.write("")
    st.write("")
    st.write("")

    st.markdown("""
    <h1 style="
        text-align:center;
        color:white;
        font-size:40px;
    ">
        Welcome to Smart Money
    </h1>

    <p style="
        text-align:center;
        color:#E6BDCC;
        font-size:22px;
    ">
        Your Financial Assistant
    </p>

    <div style="
        text-align:center;
        font-size:75px;
        padding:20px;
    ">
        💰
    </div>

    <p style="
        text-align:center;
        color:white;
        font-size:16px;
    ">
        Manage your money, track your expenses,
        and achieve your savings goals.
    </p>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        if st.button(
            "💰 GET STARTED",
            use_container_width=True
        ):

            st.session_state.started = True

            st.rerun()


# =====================================
# MAIN APPLICATION
# =====================================

else:

    st.title("Your Monthly Financial Dashboard")

    st.write(
        "Enter your income and expenses "
        "to manage your monthly budget."
    )

    st.divider()

    # =================================
    # MONTHLY INCOME
    # =================================

    st.header("1. Monthly Income")

    salary = st.number_input(
        "Enter your monthly salary (JD)",
        min_value=0.0,
        value=0.0,
        step=10.0
    )

    # =================================
    # MONTHLY EXPENSES
    # =================================

    st.header("2. Monthly Expenses")

    col1, col2 = st.columns(2)

    with col1:

        rent = st.number_input(
            "Rent (JD)",
            min_value=0.0,
            step=5.0
        )

        bills = st.number_input(
            "Bills (JD)",
            min_value=0.0,
            step=5.0
        )

        transportation = st.number_input(
            "Transportation (JD)",
            min_value=0.0,
            step=5.0
        )

        installments = st.number_input(
            "Installments (JD)",
            min_value=0.0,
            step=5.0
        )

    with col2:

        food = st.number_input(
            "Food (JD)",
            min_value=0.0,
            step=5.0
        )

        shopping = st.number_input(
            "Shopping (JD)",
            min_value=0.0,
            step=5.0
        )

        entertainment = st.number_input(
            "Entertainment (JD)",
            min_value=0.0,
            step=5.0
        )

        other = st.number_input(
            "Other Expenses (JD)",
            min_value=0.0,
            step=5.0
        )

    # =================================
    # SAVINGS GOAL
    # =================================

    st.header("3. Savings Goal")

    savings_goal = st.number_input(
        "Enter your monthly savings goal (JD)",
        min_value=0.0,
        step=10.0
    )

    # =================================
    # EXPENSE LIST
    # =================================

    expenses = [
        rent,
        bills,
        transportation,
        installments,
        food,
        shopping,
        entertainment,
        other
    ]

    expense_names = [
        "Rent",
        "Bills",
        "Transportation",
        "Installments",
        "Food",
        "Shopping",
        "Entertainment",
        "Other"
    ]

    # =================================
    # CALCULATE BUDGET
    # =================================

    if st.button("Calculate My Budget"):

        if salary <= 0:

            st.error(
                "Please enter your monthly salary."
            )

        else:

            total_expenses = calculate_total(expenses)

            remaining = calculate_remaining(
                salary,
                total_expenses
            )

            available_after_saving = (
                remaining - savings_goal
            )

            st.divider()

            # =================================
            # FINANCIAL RESULTS
            # =================================

            st.header("4. Your Financial Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Monthly Salary",
                f"{salary:.2f} JD"
            )

            col2.metric(
                "Total Expenses",
                f"{total_expenses:.2f} JD"
            )

            col3.metric(
                "Remaining Balance",
                f"{remaining:.2f} JD"
            )

            # =================================
            # FINANCIAL MESSAGES
            # =================================

            if remaining < 0:

                st.error(
                    "Warning! Your expenses are higher "
                    "than your monthly salary."
                )

            else:

                st.success(
                    f"Your remaining balance is "
                    f"{remaining:.2f} JD."
                )

                if available_after_saving >= 0:

                    st.info(
                        f"After your savings goal, "
                        f"you will have "
                        f"{available_after_saving:.2f} JD left."
                    )

                else:

                    st.warning(
                        "Your savings goal is higher "
                        "than your available balance."
                    )

            # =================================
            # SAVINGS GOAL ANALYSIS
            # =================================

            st.subheader("Savings Goal Analysis")

            if savings_goal > 0:

                savings_progress = min(
                    max(remaining / savings_goal, 0),
                    1
                )

                st.progress(savings_progress)

                st.write(
                    f"Your remaining balance covers "
                    f"{savings_progress * 100:.1f}% "
                    f"of your savings goal."
                )

            else:

                st.write(
                    "Enter a savings goal to see your analysis."
                )

            st.divider()

            # =================================
            # EXPENSE ANALYSIS
            # =================================

            st.header("5. Expense Analysis")

            df = pd.DataFrame({
                "Category": expense_names,
                "Amount": expenses
            })

            df = df[df["Amount"] > 0]

            if not df.empty:

                col1, col2 = st.columns(2)

                # PIE CHART

                with col1:

                    st.subheader("Expenses by Category")

                    colors = [
                        "#F4A6C1",
                        "#E7C66B",
                        "#83C9D4",
                        "#A9D18E",
                        "#B9A1E8",
                        "#F18F6B",
                        "#7FA8E8",
                        "#E9E9E9"
                    ]

                    fig = px.pie(
                        df,
                        names="Category",
                        values="Amount",
                        hole=0.40,
                        color_discrete_sequence=colors
                    )

                    fig.update_traces(
                        textposition="inside",
                        textinfo="label+percent",
                        textfont=dict(
                            color="white",
                            size=12
                        ),
                        marker=dict(
                            line=dict(
                                color="#350819",
                                width=2
                            )
                        )
                    )

                    fig.update_layout(
                        paper_bgcolor="#350819",
                        font=dict(color="white"),
                        showlegend=True,
                        legend=dict(
                            font=dict(color="white")
                        )
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                # BAR CHART

                with col2:

                    st.subheader("Expense Comparison")

                    fig2 = px.bar(
                        df,
                        x="Category",
                        y="Amount",
                        color="Category",
                        color_discrete_sequence=colors,
                        text="Amount"
                    )

                    fig2.update_traces(
                        texttemplate="%{text:.2f}",
                        textposition="outside",
                        textfont=dict(
                            color="white",
                            size=12
                        )
                    )

                    fig2.update_layout(
                        paper_bgcolor="#350819",
                        plot_bgcolor="#350819",
                        font=dict(color="white"),
                        showlegend=False,
                        xaxis=dict(
                            title="Expense Category",
                            tickfont=dict(color="white"),
                            title_font=dict(color="white")
                        ),
                        yaxis=dict(
                            title="Amount (JD)",
                            tickfont=dict(color="white"),
                            title_font=dict(color="white"),
                            gridcolor="#78445A"
                        )
                    )

                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )

                # =================================
                # EXPENSE TABLE
                # =================================

                st.subheader("Expense Details")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "Enter your expenses to see your charts."
                )

            st.divider()

            # =================================
            # FOOTER
            # =================================

            st.markdown("""
            <p style="
                text-align:center;
                color:#E6BDCC;
                font-size:16px;
            ">
                Manage Your Money, Build Your Future.
            </p>
            """, unsafe_allow_html=True)

    # =================================
    # BACK BUTTON
    # =================================

    if st.button("Back to Welcome Page"):

        st.session_state.started = False

        st.rerun()
