import streamlit as st
from faker import Faker
import pandas as pd
fake = Faker()

# Initialize faker and an empty dataframe:

if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame(columns = [
        'Name','Email','Phone','Position','Location','Resume'
    ])


# Build input form sidebar for manual entry
st.sidebar.header("Add Manual Application")
name = st.sidebar.text_input("Name")
email = st.sidebar.text_input("Email")
phone = st.sidebar.text_input("Phone")
position = st.sidebar.selectbox("Position",["Engineer","Designer","Manager",])
location = st.sidebar.text_input("Location")
resume = st.sidebar.text_area("Resume text")
if st.sidebar.button("Add Applicant"):
    new_row = pd.DataFrame([{
        'Name': name,
        'Email':email,
        'Phone':phone,
        'Position':position,
        'Location':location,
        'Resume':resume
    }])
    st.session_state.df = pd.concat([st.session_state.df,new_row],ignore_index=True)

#Generate fake applicants with one click:
if st.button("Generate Fake Application"):
    fake_row = pd.DataFrame([{
        'Name': fake.name(),
        'Email':fake.email(),
        'Phone': fake.phone_number(),
        'Position': fake.job().split(' ')[0],
        'Location' : fake.city(),
        'Resume' : fake.paragraph(nb_sentences=3)
    }])
    st.session_state.df = pd.concat([st.session_state.df,fake_row],ignore_index=True)

    # Display the table and add simple filters:

st.header("Applicant List")
position_filter = st.selectbox("Filter by Position ",["All"] + st.session_state.df['Position'].unique().tolist())

df = st.session_state.df 
if position_filter != "All":
    df = df[df['Position'] == position_filter]
st.dataframe(df)

#Allow csv download
csv = df.to_csv(index = False).encode('utf-8')
st.download_button(
    label = "Download csv",
    data = csv,
    file_name = 'applicants.csv',
    mime = 'text/csv'
)
