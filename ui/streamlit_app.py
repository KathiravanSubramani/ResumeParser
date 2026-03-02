import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("📄 Resume Parser")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

if uploaded_file:
    if st.button("Extract"):
        with st.spinner("Processing..."):
            files = {"file": uploaded_file}
            response = requests.post(f"{API_URL}/api/upload", files=files)

        if response.status_code == 200:
            data = response.json()
            st.success("Extraction Complete!")

            resume = data["extracted_data"]

            st.subheader("👤 Contact")
            st.json(resume["contact"])

            st.subheader("📝 Summary")
            st.write(resume["summary"])

            st.subheader("💼 Work Experience")
            for job in resume["work_experience"] or []:
                st.markdown(f"**{job['role']} at {job['company']}**")
                st.write(job["duration"])
                for r in job["responsibilities"] or []:
                    st.write(f"- {r}")

            st.subheader("🎓 Education")
            st.json(resume["education"])

            st.subheader("🛠 Skills")
            st.write(", ".join(resume["skills"] or []))

            st.subheader("📜 Certifications")
            st.write(", ".join(resume["certifications"] or []))

        else:
            st.error("Error processing resume")