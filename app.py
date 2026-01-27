import google.generativeai as genai
from PIL import Image
import os
import streamlit as st
import datetime as dt
st.markdown("""
<div style="text-align: center;">
  <h1 style="color:#ff8c00; margin-top: 0.25rem;font-size:30px">Structural Defect Identification</h1>
</div>
""", unsafe_allow_html=True)
gemini_api_key=os.getenv("GOOGLE_API_KEY2")
genai.configure(api_key=gemini_api_key)
model=genai.GenerativeModel("gemini-2.5-flash-lite")
st.sidebar.title("Upload Image of Structural Defect")
uploaded_file = st.sidebar.file_uploader("Choose an image...", type=["jpg", "jpeg", "png","jfif"],accept_multiple_files=True)

if uploaded_file:
    uploaded_file=Image.open(uploaded_file[0])
    st.sidebar.success("Image uploaded successfully!")
    st.sidebar.subheader("uploaded image:")
    st.sidebar.image(uploaded_file)
    
# lets create the main page
st.subheader(":orange[this application takes the image of structural defect and]")
title=st.text_input("enter the title of the report")
name=st.text_input("enter the name of the person who has prepared the report")
desig=st.text_input("enter the designation of the person who has prepared the report")    
orgz=st.text_input("enter the organization name")


if st.button("SUBMIT"):
    with st.spinner('processing...'):
        prompt=f'''
        <Role> you are a structural defect identification expert and civil engineer with 20+ years experience
        <Goal> you need to prepare a detailed report on the structural defects identified in the images shared by the user
        The report should be detailed and should include the possible causes and remedies for each defect identified
        <context>the images shared has been attached
        <format> 
        follow the steps to prepare the report:
        * Add title at the top the report as the title provided by the user is{title}
        * add name, designation and  organizarion of a person who has prepared the report also include the date 
        name:{name} 
        designation: {desig}
        organization:{orgz}
        date:{dt.datetime.now().date()}
        * identify and classify the defect for eg: crack,spalling,corrosion,honeycombing etc.
        * there could be more than one defects in images. Identify each and every defect seperately 
        * for each defect provide the possible causes of the defect
        * for each defect suggest the possible remedies to fix the defect
        * provide a short discription for each defect identified
        * for each defect measure the sevearity as low medium or high. Also mentioning in the defectis inevidable or not
        * Provide the short term and long term solution for the repair along with an estimated cost in inr and estimated time required for the repair
        <Instruction>
        * Do not include html formats
        * the report generated should be in word format.
        * use bullet points and tables where ever necessary.
        * make sure the report does not exceed more than 3 pages.
        '''
        resp=model.generate_content([prompt,uploaded_file])
        st.write(resp.text)
        if st.download_button(label="clock to download",
                            data=resp.text,
                            file_name='structural_defect_report.txt',
                            mime='text/plain'):
            st.success("report downloaded successfully!")