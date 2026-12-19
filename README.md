# 🔍 PlagiScan AI 4.0

### AI Writing Detection & Web Similarity Analysis

PlagiScan AI is a Python-based content analysis application
that combines Natural Language Processing, Transformer-based
text classification and internet similarity checking through
an interactive Streamlit dashboard.

## 🚀 Features

- AI-generated text classification
- Sentence-level colour highlighting
- Internet similarity checking
- Matching website identification
- PDF, DOCX and TXT document support
- Interactive analysis dashboard
- Downloadable PDF reports
- Section-wise content analysis

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| Streamlit | Web Application |
| PyTorch | Deep Learning Inference |
| Transformers | NLP Model Integration |
| DeBERTa V3 Large | Text Classification |
| DDGS | Internet Search |
| ReportLab | PDF Generation |
| PyPDF | PDF Processing |
| Python-docx | Word Processing |

## 🧠 AI Model

The application integrates the pretrained TextSight V23
model based on DeBERTa V3 Large.

Model: [TextSight V23](https://huggingface.co/textsightai/textsight-detector-v23-custom)

The system uses classification margins to identify
AI-leaning and human-leaning writing patterns.

## 📂 Project Structure

| File | Description |
|---|---|
| app_v4.py | Main application |
| advanced_detector.py | Pretrained model loading |
| ai_detector_v4.py | AI detection engine |
| file_reader.py | Document extraction |
| text_analyzer.py | Text preprocessing |
| web_checker.py | Web similarity analysis |
| report_v4.py | PDF report generation |
| requirements.txt | Project dependencies |

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Biprodipghosh/PlagiScan-AI.git
```

Navigate to the project directory:

```bash
cd PlagiScan-AI
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app_v4.py
```

The pretrained model downloads automatically on first use.

## 📊 Analysis Workflow

1. Upload a document or paste text.
2. Extract and preprocess textual content.
3. Analyse writing patterns using the pretrained model.
4. Highlight individual sentence classifications.
5. Optionally compare selected phrases with web search results.
6. Generate a downloadable PDF report.

## 🔮 Future Improvements

- Multilingual AI detection
- Semantic similarity analysis
- Improved web search coverage
- User authentication
- Analysis history
- Additional model evaluation

## ⚠️ Limitations

AI detection results are experimental and may contain
false positives and false negatives.

Internet similarity checking compares up to five selected
phrases with search result snippets. It does not provide
exhaustive plagiarism detection.

External web searches require user permission.
Results should be manually reviewed before drawing conclusions.

## 📌 Project Status

Version 4.0 | Functional Prototype
