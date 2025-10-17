# 🕊️ AI for Social Stability: Hate Speech Detection App  
**Aligned with UN SDG 16 — Peace, Justice & Strong Institutions**

---

## 📘 Overview  
This project uses **Natural Language Processing (NLP)** and **Machine Learning (ML)** to detect and classify hate speech, offensive language, and neutral content from social media posts.  
It supports **online peace, transparency, and justice** under the United Nations Sustainable Development Goal (SDG) 16.

---

## 🎯 SDG Problem Addressed  
Hate speech and misinformation threaten peace and justice by fueling conflict, discrimination, and division.  
This project provides a scalable AI-driven approach to identify such harmful content and promote **inclusive and peaceful digital communication**.

---

## 🧠 Machine Learning Approach  

| Step | Description |
|------|--------------|
| **Dataset** | HateXplain — annotated text dataset labeled as *Hate Speech*, *Offensive*, or *Normal*. |
| **Preprocessing** | Tokenization, stopword removal, and TF-IDF vectorization for text representation. |
| **Model** | Logistic Regression classifier for multi-class text classification. |
| **Evaluation** | Confusion Matrix, Classification Report, and WordCloud visualizations. |

---

## 📊 Results Summary  
- ✅ **High accuracy** in distinguishing hate and offensive content.  
- ☁️ **WordClouds** highlight influential terms per label.  
- ⚖️ **Balanced precision and recall** achieved for real-world usability.  

---

## 🧭 Ethical Considerations  
- Promotes **peaceful dialogue** and reduces harmful content exposure.  
- Ensures **fairness and transparency** in AI decisions.  
- Designed for **educational and research purposes** — not censorship.  
- Supports **SDG 16** by encouraging responsible digital communities.

---

## 🚀 Deployment  

### Run Locally:
```bash
# 1️⃣ Install dependencies
pip install -r requirements.txt

# 2️⃣ Run the app
streamlit run app.py

📂 AI_for_Social_Stability
│
├── app.py                  # Streamlit app file
├── hate_model.pkl          # Trained model
├── tfidf_vectorizer.pkl    # TF-IDF vectorizer
├── AI_for_Social_Stability_Presentation.pptx  # Project presentation
├── AI_for_Social_Stability_Report.pdf         # 1-page report
└── README.md               # Project documentation
