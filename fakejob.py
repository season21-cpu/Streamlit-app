import streamlit as st
from faker import Faker
import random
import pandas as pd

# Initialize Faker
fake = Faker()

# Page title
st.title("💼 Fake Job Applications Generator")

# Input: number of applications
num_applications = st.number_input("How many fake applications do you want to generate?", 
                                   min_value=1, max_value=100, value=5, step=1)

# Button to generate
if st.button("Generate Applications"):
    applications = []

    # Generate fake applications
    for _ in range(num_applications):
        name = fake.name()
        email = fake.email()
        phone = fake.phone_number()
        position = random.choice(["Data Analyst", "Data Scientist", "AI/ML Engineer", "Software Developer"])
        experience = random.choice(["Yes", "No"])
        skills_list = ["Python", "SQL", "Machine Learning", "Data Visualization", "Excel", "Deep Learning"]
        skills = ", ".join(random.sample(skills_list, k=random.randint(1, len(skills_list))))

        applications.append({
            "Name": name,
            "Email": email,
            "Phone": phone,
            "Position": position,
            "Experience": experience,
            "Skills": skills
        })

    # Convert to DataFrame
    df = pd.DataFrame(applications)

    # Show table
    st.subheader("📄 Generated Applications")
    st.dataframe(df)

    # Download as CSV
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇️ Download CSV",
        data=csv,
        file_name="fake_job_applications.csv",
        mime="text/csv",
    )
