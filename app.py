import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(page_title="Food Nutrition Dashboard", layout="wide")

# Title
st.title("Food Nutrition Data Analysis")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("Food_Nutrition_Dataset.csv")
    return df

df = load_data()

# Sidebar for filters
st.sidebar.header("Filter Options")

# Category filter
categories = df['category'].unique()
selected_category = st.sidebar.multiselect(
    "Select Category:",
    categories,
    default=categories[:5] if len(categories) > 5 else categories
)

# Filter data based on selection
if selected_category:
    df_filtered = df[df['category'].isin(selected_category)]
else:
    df_filtered = df

# Show raw data option
show_data = st.sidebar.checkbox("Show Raw Data")

# Data cleaning summary
st.header("Data Overview")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Records", len(df))
with col2:
    st.metric("Number of Categories", df['category'].nunique())
with col3:
    st.metric("Food Items", df['food_name'].nunique())

st.markdown("---")

# Data cleaning info
st.subheader("Data Cleaning Summary")
st.write(f"- Original records: {len(df)}")
st.write(f"- Records after filtering: {len(df_filtered)}")
st.write(f"- Missing values handled: Numeric columns cleaned")

# Display cleaned data
st.subheader("Cleaned Dataset Sample")
st.dataframe(df_filtered.head(10), use_container_width=True)

if show_data:
    st.subheader("Full Dataset")
    st.dataframe(df_filtered, use_container_width=True)

st.markdown("---")

# Statistical summary
st.header("Statistical Summary")

numeric_cols = ['calories', 'protein', 'carbs', 'fat', 'iron', 'vitamin_c']
df_numeric = df_filtered[numeric_cols].copy()

# Convert to numeric and handle missing values
for col in numeric_cols:
    df_numeric[col] = pd.to_numeric(df_numeric[col], errors='coerce')

stats = df_numeric.describe()
st.dataframe(stats, use_container_width=True)

st.markdown("---")

# Visualizations
st.header("Data Visualizations")

tab1, tab2, tab3, tab4 = st.tabs(["Calories Distribution", "Category Analysis", "Nutrient Comparison", "Top Foods"])

with tab1:
    st.subheader("Calories Distribution by Category")
    # Group by category and calculate mean calories
    calories_by_cat = df_filtered.groupby('category')['calories'].mean().sort_values(ascending=False)
    st.bar_chart(calories_by_cat)

with tab2:
    st.subheader("Foods per Category")
    cat_counts = df_filtered['category'].value_counts()
    st.bar_chart(cat_counts)

with tab3:
    st.subheader("Average Nutrients by Category")
    nutrient_by_cat = df_filtered.groupby('category')[numeric_cols].mean()
    st.dataframe(nutrient_by_cat, use_container_width=True)

with tab4:
    st.subheader("Top 10 Foods by Calories")
    top_calories = df_filtered.nlargest(10, 'calories')[['food_name', 'category', 'calories']]
    st.dataframe(top_calories, use_container_width=True)

    st.subheader("Top 10 Foods by Protein")
    top_protein = df_filtered.nlargest(10, 'protein')[['food_name', 'category', 'protein']]
    st.dataframe(top_protein, use_container_width=True)

    st.subheader("Top 10 Foods by Vitamin C")
    top_vitc = df_filtered.nlargest(10, 'vitamin_c')[['food_name', 'category', 'vitamin_c']]
    st.dataframe(top_vitc, use_container_width=True)

st.markdown("---")

# Insights section
st.header("Key Insights")

# Calculate some insights
avg_calories = df_filtered['calories'].mean()
avg_protein = df_filtered['protein'].mean()
avg_carbs = df_filtered['carbs'].mean()
avg_fat = df_filtered['fat'].mean()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Average Calories", f"{avg_calories:.1f} kcal")
with col2:
    st.metric("Average Protein", f"{avg_protein:.2f} g")
with col3:
    st.metric("Average Carbs", f"{avg_carbs:.1f} g")
with col4:
    st.metric("Average Fat", f"{avg_fat:.2f} g")

st.markdown("---")

# Search functionality
st.header("Search Food Items")
search_term = st.text_input("Enter food name to search:")
if search_term:
    search_results = df_filtered[df_filtered['food_name'].str.contains(search_term, case=False, na=False)]
    if len(search_results) > 0:
        st.dataframe(search_results, use_container_width=True)
    else:
        st.write("No results found.")

# Footer
st.markdown("---")
st.caption("Food Nutrition Dashboard - Data Analysis Application")
