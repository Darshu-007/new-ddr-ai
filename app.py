import streamlit as st
from utils import extract_text_from_pdf, generate_ddr

st.title("AI DDR Report Generator")

inspection_file = st.file_uploader("Upload Inspection Report", type=["pdf"])
thermal_file = st.file_uploader("Upload Thermal Report", type=["pdf"])

if inspection_file and thermal_file:
    st.success("Files uploaded successfully!")

    if st.button("Generate DDR Report"):
        with st.spinner("Processing..."):

            inspection_text = extract_text_from_pdf(inspection_file)
            thermal_text = extract_text_from_pdf(thermal_file)

            report = generate_ddr(inspection_text, thermal_text)

            st.subheader("Generated DDR Report")
            st.write(report)