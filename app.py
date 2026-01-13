import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Title and Subheader
st.title('Data Analysis Project 7')
st.subheader('Data analysis using spyder and streamlit')

# 2. Upload Dataset
upload = st.file_uploader('Upload your dataset (in csv format)', type=['csv'])

# Read dataset ONLY after upload
if upload is not None:
    df = pd.read_csv(upload)
    
#3. Showing Dataset
if upload is not None:
    if st.checkbox('Preview Dataset'):
        if st.button('Head'):
            st.write(df.head())
        if st.button('Tail'):
            st.write(df.tail())

#4. Check datatype of each column
if upload is not None:
    if st.checkbox('Display Datatypes of Each Column'):
        st.text('Datatypes')
        st.write(df.dtypes)

#5. Find size of the dataset (like number of rows and columns)
if upload is not None:
    data_shape = st.radio("Which dimention do you want to check?", ('Rows','Columns'))
    
    if data_shape == 'Rows':
        st.text('Number of rows:')
        st.write(df.shape[0])
    
    if data_shape == 'Columns':
        st.text('Number of columns:')
        st.write(df.shape[1])


#6. Check Null values in our dataset
if upload is not None:
    test = df.isnull().values.any()
    if test == True:
        if st.checkbox('Missing Values in Dataset:'):
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.heatmap(df.isnull(), ax=ax)
            ax.set_title("Missing Values Heatmap")
            st.pyplot(fig)
    else:
        st.success('Congratulations!! your dataset doesnot has any missing values!!')

#7. Find the duplicate Values in the dataset
if upload is not None:
    test = df.duplicated().any()
    if test == True:
        st.warning('The dataset contains some dupliacte values!!')
        dup = st.selectbox("Do you want to remove dupliacte values?", ('Select One', 'Yes', 'No'))
        
        if dup == 'Yes':
            df = df.drop_duplicates()
            st.text('Duplicates are removed..!')
        if dup == 'No':
            st.text('Ok No Problem..!')


#8. Get Overall statistics
if upload is not None:
    if st.checkbox('Summery of the dataset'):
        st.write(df.describe(include = 'all'))
        
# about section
if st.button('About The App'):
    st.text('Built with streamlit')
    st.text('Thanks to streamlit')

#by
if st.checkbox('By'):
    st.success('Mmk')


