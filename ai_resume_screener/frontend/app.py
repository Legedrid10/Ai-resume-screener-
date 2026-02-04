
import streamlit as st
import requests
import pandas as pd
import os

API_URL = "http://backend:8000" if os.getenv("DOCKER_ENV") else "http://localhost:8000"

st.set_page_config(page_title="AI Resume Screener", layout="wide")

st.title("AI Resume Screener")

st.header("1. Upload Resumes")
uploaded_resumes = st.file_uploader("Upload Resumes (PDF/TXT)", type=["pdf", "txt"], accept_multiple_files=True)

if st.button("Process Resumes"):
    if uploaded_resumes:
        progress_bar = st.progress(0)
        for i, resume in enumerate(uploaded_resumes):
            files = {"file": (resume.name, resume, resume.type)}
            try:
                response = requests.post(f"{API_URL}/upload_resume", files=files)
                if response.status_code == 200:
                    st.success(f"Processed: {resume.name}")
                else:
                    st.error(f"Failed to process {resume.name}: {response.text}")
            except Exception as e:
                st.error(f"Error connecting to backend: {e}")
            progress_bar.progress((i + 1) / len(uploaded_resumes))
    else:
        st.warning("Please upload at least one resume.")

st.header("2. Match with Job Description")
uploaded_jd = st.file_uploader("Upload Job Description (PDF/TXT)", type=["pdf", "txt"])
top_k = st.slider("Number of Top Matches", 1, 20, 5)

if st.button("Find Matches"):
    if uploaded_jd:
        files = {"file": (uploaded_jd.name, uploaded_jd, uploaded_jd.type)}
        params = {"top_k": top_k}
        try:
            response = requests.post(f"{API_URL}/match", files=files, params=params)
            if response.status_code == 200:
                results = response.json()["matches"]
                if results:
                    st.subheader("Top Matches")
                    data = []
                    for res in results:
                        data.append({
                            "Resume": res["id"],
                            "Similarity Score": f"{res['score']:.4f}",
                            "Text Preview": res["metadata"].get("text_preview", "")
                        })
                    st.table(pd.DataFrame(data))
                else:
                    st.info("No matches found.")
            else:
                st.error(f"Failed to match: {response.text}")
        except Exception as e:
            st.error(f"Error connecting to backend: {e}")
    else:
        st.warning("Please upload a Job Description.")
