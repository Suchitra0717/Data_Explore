import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Explorer", layout="wide")

st.title("📊 Data Explorer - Understand Your Dataset")
st.write("Upload a CSV file and explore basic statistics with histogram.")

# File upload
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    # Read dataset
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(df)

    # Select numeric columns only
    numeric_columns = df.select_dtypes(include=['number']).columns.tolist()

    if len(numeric_columns) == 0:
        st.warning("No numeric columns found in the dataset.")
    else:
        selected_column = st.selectbox("Select a numeric column", numeric_columns)

        if selected_column:
            st.subheader(f"Statistics for '{selected_column}'")

            col_data = df[selected_column].dropna()

            mean_val = col_data.mean()
            median_val = col_data.median()
            std_val = col_data.std()
            min_val = col_data.min()
            max_val = col_data.max()
            mode_val = col_data.mode().iloc[0] if not col_data.mode().empty else "No Mode"

            # Display statistics
            st.write(f"**Mean:** {mean_val:.2f}")
            st.write(f"**Median:** {median_val:.2f}")
            st.write(f"**Mode:** {mode_val}")
            st.write(f"**Standard Deviation:** {std_val:.2f}")
            st.write(f"**Minimum:** {min_val}")
            st.write(f"**Maximum:** {max_val}")

            # Histogram
            st.subheader("Histogram")
            fig, ax = plt.subplots()
            ax.hist(col_data, bins=10, edgecolor='black')
            ax.set_title(f"Distribution of {selected_column}")
            ax.set_xlabel(selected_column)
            ax.set_ylabel("Frequency")
            st.pyplot(fig)

            # Insights
            st.subheader("Insights")
            st.write("1. Mean shows the average value of the selected column.")
            st.write("2. Median shows the middle value of the data.")
            st.write("3. Standard deviation shows how spread out the values are.")
            st.write("4. Histogram helps understand the distribution pattern.")
            st.write("5. By comparing mean and median, we can identify skewness in data.")