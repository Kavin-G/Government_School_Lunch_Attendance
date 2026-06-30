import streamlit as st
import pandas as pd
import calendar
from datetime import date

from tn_holidays import get_holidays
from excel_export import export_to_excel

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="Government School Lunch Attendance",
    page_icon="🍛",
    layout="wide"
)

st.title("🍛 Government School Lunch Attendance System")

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

# ---------------------------------------------------
# School Information
# ---------------------------------------------------

st.subheader("School Information")

school_name = st.text_input(
    "School Name",
    value="Government Higher Secondary School"
)

col1, col2 = st.columns(2)

with col1:
    year = st.selectbox(
        "Academic Year",
        list(range(2024, 2036)),
        index=2
    )

with col2:
    month = st.selectbox(
        "Month",
        list(range(1, 13)),
        format_func=lambda x: calendar.month_name[x]
    )
# ---------------------------------------------------
# June Reopening
# ---------------------------------------------------

school_reopen_day = 1

if month == 6:

    school_reopen_day = st.number_input(
        "School Reopening Day",
        min_value=1,
        max_value=30,
        value=2,
        step=1
    )

# ---------------------------------------------------
# Generate Working Days
# ---------------------------------------------------

month_days = calendar.monthrange(year, month)[1]

holidays = get_holidays(year)

working_days = []

for day in range(1, month_days + 1):

    if month == 6 and day < school_reopen_day:
        continue

    current_date = date(year, month, day)

    # Sunday
    if current_date.weekday() == 6:
        continue

    # Government Holiday
    if current_date in holidays:
        continue

    working_days.append(current_date)

# ---------------------------------------------------
# Working Saturdays
# ---------------------------------------------------

st.subheader("Working Saturdays")

selected_saturdays = []

saturdays = [
    d for d in working_days
    if d.weekday() == 5
]

if len(saturdays):

    cols = st.columns(4)

    for i, sat in enumerate(saturdays):

        with cols[i % 4]:

            if st.checkbox(
                sat.strftime("%d-%m-%Y"),
                value=True
            ):
                selected_saturdays.append(sat)

final_days = []

for d in working_days:

    if d.weekday() == 5:

        if d in selected_saturdays:
            final_days.append(d)

    else:
        final_days.append(d)

# ---------------------------------------------------
# Total Working Days
# ---------------------------------------------------

total_working_days = len(final_days)

st.success(
    f"📅 Total Working Days : {total_working_days}"
)

# ---------------------------------------------------
# Create Attendance Data
# ---------------------------------------------------



# ---------------------------------------------------
# Attendance Register
# ---------------------------------------------------

attendance_data = []

for i, d in enumerate(final_days, start=1):

    attendance_data.append(
        {
            "S.No": i,
            "Date": d.strftime("%d-%m-%Y"),
            "Day": d.strftime("%A"),
            "SC": 0,
            "OBC": 0,
        }
    )

attendance_df = pd.DataFrame(attendance_data)

if "attendance" not in st.session_state:
    st.session_state.attendance = attendance_df.copy()

# Reset when month changes
if len(st.session_state.attendance) != len(attendance_df):
    st.session_state.attendance = attendance_df.copy()

st.subheader("Enter Daily Attendance")

dates = st.session_state.attendance["Date"].tolist()

selected_date = st.selectbox(
    "Select Date",
    dates
)

selected_index = dates.index(selected_date)

col1, col2 = st.columns(2)

with col1:

    sc = st.number_input(
        "SC",
        min_value=0,
        value=int(
            st.session_state.attendance.loc[selected_index, "SC"]
        ),
        step=1
    )

with col2:

    obc = st.number_input(
        "OBC",
        min_value=0,
        value=int(
            st.session_state.attendance.loc[selected_index, "OBC"]
        ),
        step=1
    )

if st.button("💾 Save Attendance"):

    st.session_state.attendance.loc[selected_index, "SC"] = sc
    st.session_state.attendance.loc[selected_index, "OBC"] = obc

    st.success("Attendance Saved Successfully")

# ---------------------------------------------------
# Attendance Register
# ---------------------------------------------------

display_df = st.session_state.attendance.copy()

display_df["Total"] = (
    display_df["SC"].astype(int)
    + display_df["OBC"].astype(int)
)

st.subheader("Attendance Register")

st.dataframe(
    display_df,
    width="stretch",
    hide_index=True
)

# ---------------------------------------------------
# Grand Total
# ---------------------------------------------------

total_sc = int(display_df["SC"].sum())
total_obc = int(display_df["OBC"].sum())
grand_total = int(display_df["Total"].sum())

st.subheader("Grand Total")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("SC Total", total_sc)

with col2:
    st.metric("OBC Total", total_obc)

with col3:
    st.metric("Grand Total", grand_total)

# ---------------------------------------------------
# Export
# ---------------------------------------------------

st.subheader("Export")

excel_data = export_to_excel(
    school_name=school_name,
    year=year,
    month=calendar.month_name[month],
    total_working_days=total_working_days,
    attendance_df=display_df
)

st.download_button(
    label="📥 Download Excel Report",
    data=excel_data,
    file_name=f"{school_name}_{calendar.month_name[month]}_{year}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        color:gray;
        font-size:14px;">
        🍛 <b>Government School Lunch Attendance System</b><br>
        <small>© 2026 | Version 2.0 | Developed by Kavin G</small>
    </div>
    """,
    unsafe_allow_html=True
)