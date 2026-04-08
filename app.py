import streamlit as st
from alignment import needleman_wunsch, smith_waterman
from utils import read_fasta
from visualization import color_alignment

st.title("Advanced Sequence Alignment Tool")

method = st.selectbox("Choose Alignment Type", ["Global", "Local"])

st.subheader("Enter Sequence")
seq1 = st.text_area("Sequence1")
seq2 = st.text_area("Sequence2")

st.subheader("Or Upload FASTA Files")
file1 = st.file_uploader("upload FASTA 1", type=["fasta"])
file2 = st.file_uploader("upload FASTA 2", type=["fasta"])

if file1:
    seq1 = read_fasta(file1)
if file2:
    seq2 = read_fasta(file2)

if st.button("Align"):
    if seq1 and seq2:
        if method == "Global":
         a1, a2, score = needleman_wunsch(seq1, seq2)
        else:
         a1, a2, score = smith_waterman(seq1, seq2)

        st.subheader("Alignment Result")
        st.markdown(color_alignment(a1, a2) , unsafe_allow_html=True)
        st.markdown(color_alignment(a2, a1) , unsafe_allow_html=True)

        st.success(f"Alignment Score : {score}")

    else:
       st.error("Please enter or upload sequences!")



