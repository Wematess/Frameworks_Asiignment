import pandas as pd

# Load the dataset
# Assuming 'metadata.csv' is in the same directory as your script or notebook
df = pd.read_csv('metadata.csv')

# Display basic information about the DataFrame
print(df.info())
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Check for the number of missing values per column
print("\nNumber of missing values per column:")
print(df.isnull().sum())

# Drop rows where 'title' or 'abstract' is missing
df_cleaned = df.dropna(subset=['title', 'abstract'])

# For demonstration, fill 'journal' missing values with 'Unknown'
df['journal'].fillna('Unknown', inplace=True)

# Verify the changes
print("\nNumber of missing values after cleaning:")
print(df_cleaned.isnull().sum())


import matplotlib.pyplot as plt
import seaborn as sns

# Convert 'publish_time' to datetime objects
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year and month
df['year'] = df['publish_time'].dt.year

# Count publications per year
publications_by_year = df['year'].value_counts().sort_index()

# Plot the data
plt.figure(figsize=(12, 6))
sns.lineplot(x=publications_by_year.index, y=publications_by_year.values)
plt.title('Number of Publications Over Time')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.grid(True)
plt.show()

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
@st.cache_data
def load_data():
    return pd.read_csv('metadata.csv')

df = load_data()

st.title('CORD-19 Dataset Explorer')

st.header('Dataset Overview')
st.write(df.head())

# Data cleaning and preparation for visualization
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
publications_by_year = df['year'].value_counts().sort_index()

# Create and display a plot
st.header('Publications Over Time')
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(x=publications_by_year.index, y=publications_by_year.values, ax=ax)
ax.set_title('Number of Publications Over Time')
ax.set_xlabel('Year')
ax.set_ylabel('Number of Papers')
st.pyplot(fig)



