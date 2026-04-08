🧬 Advanced DNA Sequence Alignment Tool

An interactive bioinformatics web application built using Python and Streamlit to perform DNA sequence alignment using both global and local alignment algorithms.

🚀 Features

- Perform Global Alignment using Needleman–Wunsch algorithm
- Perform Local Alignment using Smith–Waterman algorithm
- Input sequences manually or upload FASTA files
- Display alignment results with color-coded visualization
- Calculate and display alignment score

🧠 Technologies Used

- Python
- NumPy
- Streamlit

📂 Project Structure

sequence-alignment-tool/
│
├── app.py
├── alignment.py
├── visualization.py
├── utils.py
├── sample1.fasta
├── sample2.fasta
├── requirements.txt
└── README.md

▶️ How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Run the application:

streamlit run app.py

3. Open in browser:

http://localhost:8501

📄 Sample Data (FASTA Format)

sample1.fasta

>Sequence_1
ATCGTACGTA

sample2.fasta

>Sequence_2
ATGGTACCTA

💡 Use Cases

- DNA sequence comparison
- Bioinformatics learning and practice
- Understanding alignment algorithms
- Educational demonstration of sequence similarity

📌 Author

Chilman Bishnoi – Aspiring Bioinformatics Analyst | Python & Data Analysis

⭐ Future Improvements

- Add scoring customization (user-defined match/mismatch/gap)
- Add multiple sequence alignment
- Export alignment results as file
- Improve UI/UX for better visualization