import streamlit as st
import html
import re

from file_reader import extract_text
from text_analyzer import analyze_text
from text_analyzer import extract_search_queries
from web_checker import check_web_plagiarism
from report_v4 import generate_pdf_v4


# Page configuration
st.set_page_config(
    page_title="PlagiScan AI",
    page_icon="🔍",
    layout="wide"
)


# Premium Dashboard Styling
st.markdown("""
<style>

.block-container {
    max-width: 1150px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(
        120deg,
        #0F172A,
        #312E81,
        #4F46E5
    );
    padding: 40px;
    border-radius: 24px;
    color: white;
    margin-bottom: 30px;
}

.hero h1 {
    color: white;
    font-size: 46px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero p {
    color: #E0E7FF;
    font-size: 18px;
}

.badge {
    background: #ffffff20;
    color: #C7D2FE;
    padding: 7px 15px;
    border-radius: 25px;
    font-size: 13px;
    font-weight: bold;
}

.stButton > button {
    width: 100%;
    height: 56px;
    background: linear-gradient(
        90deg,
        #4F46E5,
        #7C3AED
    );
    color: white;
    border: none;
    border-radius: 14px;
    font-size: 18px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #4338CA;
    color: white;
}

[data-testid="stMetric"] {
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #A5B4FC;
}

.result-card {
    padding: 26px;
    border-radius: 18px;
    text-align: center;
    margin: 12px 0;
}

.ring {
    width: 160px;
    height: 160px;
    margin: 15px auto;
    border-radius: 50%;
    display: grid;
    place-items: center;
}

.ring b {
    background: white;
    color: #172554;
    border-radius: 50%;
    width: 130px;
    height: 130px;
    display: grid;
    place-items: center;
    font-size: 27px;
}

</style>
""", unsafe_allow_html=True)


# Main Header
st.markdown("""
<div class="hero">
    <span class="badge">
        PLAGISCAN AI • VERSION 4.0
    </span>
    <h1>Check your content.</h1>
    <p>
        AI Writing Detection, Internet Similarity
        Analysis & Detailed Reports
    </p>
</div>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    st.title("🔍 PlagiScan AI")

    st.caption("Advanced Content Intelligence")

    st.divider()

    st.subheader("Analysis Settings")

    ai_enabled = st.checkbox(
        "AI Content Detection",
        value=True
    )

    sentence_enabled = st.checkbox(
        "Sentence Highlighting",
        value=True,
        disabled=not ai_enabled
    ) and ai_enabled

    st.divider()

    st.subheader("Detection Engine")

    st.write("TextSight V23")

    st.caption("DeBERTa V3 Large")

    st.caption("English Content Analysis")

    st.divider()

    st.subheader("Supported Formats")

    st.write("📄 PDF Documents")
    st.write("📝 Word Documents")
    st.write("📃 Text Files")
    st.write("📋 Direct Text")

    st.divider()

    st.caption("PlagiScan AI v4.0")


# Input section
st.subheader("Submit Your Content")

mode = st.radio(
    "Choose Input Method",
    ["Paste Text", "Upload Document"],
    horizontal=True
)

text = ""

if mode == "Paste Text":

    text = st.text_area(
        "Enter your content",
        height=260,
        placeholder="Paste your English content here..."
    )

else:

    uploaded_file = st.file_uploader(
        "Upload a document",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file:

        try:

            text = extract_text(uploaded_file)

            if text.strip():

                st.success(
                    "Document uploaded successfully."
                )

            else:

                st.warning(
                    "No readable text found."
                )

        except Exception as error:

            st.error(
                f"Unable to read document: {error}"
            )


# Document statistics
stats = analyze_text(text)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Words",
    stats["word_count"]
)

col2.metric(
    "Total Sentences",
    stats["sentence_count"]
)

col3.metric(
    "Total Characters",
    stats["character_count"]
)


# Internet search permission
queries = extract_search_queries(text)

with st.expander("Preview Internet Search Phrases"):

    if queries:

        for index, query in enumerate(queries, 1):

            st.text(f"{index}. {query}")

    else:

        st.caption("No eligible search phrases.")


if st.session_state.get("v4_input") != text:

    st.session_state["v4_input"] = text

    st.session_state["web_permission"] = False

    st.session_state.pop("v4_scan", None)


web_enabled = st.checkbox(
    "Internet Similarity Check — Allow up to five "
    "selected phrases to be sent to search engines.",
    key="web_permission"
)

settings = (
    ai_enabled,
    sentence_enabled,
    web_enabled
)


st.write("")


# Start Analysis
if st.button(
    "🔍 Analyze Content",
    type="primary",
    disabled=not text.strip()
):

    scan = {
        "text": text,
        "ai": None,
        "web": None,
        "sentences": [],
        "settings": settings,
        "errors": []
    }

    if not ai_enabled and not web_enabled:

        scan["errors"].append(
            "Please select an analysis option."
        )


    # Advanced AI Detection
    if ai_enabled:

        with st.spinner(
            "Analyzing writing patterns..."
        ):

            try:

                from ai_detector_v4 import detect_ai_v4

                scan["ai"] = detect_ai_v4(text)

            except Exception as error:

                scan["errors"].append(
                    f"AI detection failed: {error}"
                )


    # Sentence Analysis
    if (
        sentence_enabled
        and scan["ai"] is not None
    ):

        with st.spinner(
            "Analyzing individual sentences..."
        ):

            try:

                from ai_detector_v4 import analyze_sentences_v4

                scan["sentences"] = (
                    analyze_sentences_v4(text)
                )

            except Exception as error:

                scan["errors"].append(
                    f"Sentence analysis failed: {error}"
                )


    # Internet Analysis
    if web_enabled:

        if not queries:

            scan["errors"].append(
                "No eligible internet search phrases."
            )

        else:

            with st.spinner(
                "Searching internet sources..."
            ):

                try:

                    scan["web"] = check_web_plagiarism(
                        text,
                        consent=True
                    )

                except Exception as error:

                    scan["errors"].append(
                        f"Internet search failed: {error}"
                    )


    st.session_state["v4_scan"] = scan


# Retrieve results
scan = st.session_state.get("v4_scan")

if (
    not scan
    or scan["text"] != text
    or scan["settings"] != settings
):

    st.stop()


for error in scan["errors"]:

    st.warning(error)


ai = scan["ai"]
web = scan["web"]

if ai is None and web is None:

    st.stop()


# Dashboard
st.divider()

st.header("📊 Analysis Dashboard")


# AI Result Card
if ai is not None:

    prediction = ai["prediction"]

    margin = ai["margin"]

    if prediction == "AI-leaning":

        background = "#FEE2E2"
        foreground = "#991B1B"
        icon = "🤖"

    elif prediction == "Human-leaning":

        background = "#DCFCE7"
        foreground = "#166534"
        icon = "👤"

    elif prediction == "Insufficient Text":

        background = "#E5E7EB"
        foreground = "#374151"
        icon = "📄"

    else:

        background = "#FEF3C7"
        foreground = "#92400E"
        icon = "⚠️"


    st.markdown(
        f"""
        <div class="result-card"
        style="background:{background};
        color:{foreground};">

        <div style="font-size:38px;">
        {icon}
        </div>

        <div style="font-size:16px;">
        MODEL PREDICTION
        </div>

        <div style="font-size:32px;
        font-weight:800;">
        {prediction}
        </div>

        </div>
        """,
        unsafe_allow_html=True
    )


    a1, a2, a3 = st.columns(3)

    a1.metric(
        "Detection Margin",
        f"{margin:+.4f}"
        if margin is not None else "N/A"
    )

    a2.metric(
        "Sections Analyzed",
        ai["chunks"]
    )

    a3.metric(
        "Words Submitted",
        ai["word_count"]
    )


    if prediction == "Insufficient Text":

        st.warning(
            "Please provide at least 30 words."
        )


    st.info(
        "Positive margins indicate AI-leaning signals. "
        "Negative margins indicate human-leaning signals. "
        "These experimental results cannot establish "
        "who wrote the content."
    )


    # Section-wise Analysis
    if ai["details"]:

        with st.expander(
            "View Detailed Section Analysis"
        ):

            for section in ai["details"]:

                st.write(
                    f"Section {section['section']}"
                )

                st.write(
                    f"Prediction: {section['category']}"
                )

                st.write(
                    f"Margin: {section['margin']}"
                )

                st.divider()


# Sentence Highlighting
sentences = scan["sentences"]

if sentences:

    st.divider()

    st.header("🖍️ Sentence Analysis")

    high_count = sum(
        1 for item in sentences
        if item["prediction"] == "AI-leaning"
    )

    human_count = sum(
        1 for item in sentences
        if item["prediction"] == "Human-leaning"
    )

    insufficient_count = sum(
        1 for item in sentences
        if item["prediction"] == "Insufficient Text"
    )

    uncertain_count = (
        len(sentences)
        - high_count
        - human_count
        - insufficient_count
    )


    s1, s2, s3, s4 = st.columns(4)

    s1.metric("🔴 AI-leaning", high_count)

    s2.metric("🟢 Human-leaning", human_count)

    s3.metric("🟡 Uncertain", uncertain_count)

    s4.metric("⚪ Insufficient", insufficient_count)


    highlighted = ""

    for item in sentences:

        sentence = html.escape(item["sentence"])

        color = item["color"]

        tooltip = html.escape(
            item["prediction"],
            quote=True
        )

        highlighted += (
            f'<span title="{tooltip}" '
            f'style="background:{color};'
            'color:#111827;'
            'padding:4px 6px;'
            'border-radius:6px;'
            'line-height:2.5;">'
            f'{sentence}</span> '
        )


    st.write("")

    st.markdown(
        '<div style="font-size:17px;'
        'line-height:2.5;">'
        + highlighted +
        '</div>',
        unsafe_allow_html=True
    )


    st.caption(
        "Sentences containing fewer than 30 words "
        "are shown in grey. Sentence-level "
        "predictions are experimental."
    )


    with st.expander(
        "View Individual Sentence Results"
    ):

        for index, item in enumerate(sentences, 1):

            st.write(f"Sentence {index}")

            st.text(item["sentence"])

            st.write(item["prediction"])

            if item["margin"] is not None:

                st.write(
                    f"Margin: {item['margin']}"
                )

            st.divider()


# Internet Results
if web is not None:

    st.divider()

    st.header("🌐 Internet Similarity")

    checked = web["queries_checked"]

    matched = web["matched_queries"]

    failed = web["failed_queries"]


    if checked > 0:

        percentage = round(
            matched / checked * 100, 2
        )

        st.markdown(
            f"""
            <div style="text-align:center;">

            <h4>Checked Phrase Match Rate</h4>

            <div class="ring"
            style="background:conic-gradient(
            #F59E0B {percentage}%,
            #E2E8F0 0);">

            <b>{percentage}%</b>

            </div>

            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.warning(
            "No successful internet searches."
        )


    w1, w2, w3 = st.columns(3)

    w1.metric("Phrases Checked", checked)

    w2.metric("Matching Phrases", matched)

    w3.metric("Failed Searches", failed)


    if failed > 0:

        st.warning(
            "Some searches failed. "
            "Results are incomplete."
        )


    st.caption(
        "Web similarity compares selected search "
        "snippets only. The match rate does not "
        "represent document-wide plagiarism."
    )


    # Matching sources
    if web["sources"]:

        st.subheader("🔗 Matching Sources")

        for index, item in enumerate(
            web["sources"], 1
        ):

            with st.expander(f"Source {index}"):

                st.text(item["title"])

                st.text(item["snippet"])

                st.link_button(
                    "Visit Original Website",
                    item["source"]
                )


        # Web Match Highlighting
        st.subheader("Highlighted Web Matches")

        phrases = {
            item["text"]
            for item in web["sources"]
            if item["text"]
        }

        pattern = "|".join(
            re.escape(phrase)
            for phrase in sorted(
                phrases,
                key=len,
                reverse=True
            )
        )

        parts = re.split(
            f"({pattern})",
            text,
            flags=re.IGNORECASE
        )

        output = ""

        for index, part in enumerate(parts):

            safe_text = html.escape(part)

            if index % 2:

                output += (
                    '<mark style="background:#FED7AA;'
                    'color:#9A3412;'
                    'padding:4px;">'
                    f'{safe_text}</mark>'
                )

            else:

                output += safe_text


        st.markdown(
            '<div style="white-space:pre-wrap;'
            'line-height:2.3;">'
            + output +
            '</div>',
            unsafe_allow_html=True
        )


    elif checked > 0:

        st.info(
            "No exact matches found in checked snippets."
        )


# PDF Report Download
st.divider()

st.header("📥 Download Analysis Report")

try:

    pdf_data = generate_pdf_v4(scan)

    st.download_button(
        label="Download PDF Report",
        data=pdf_data,
        file_name="PlagiScan_AI_V4_Report.pdf",
        mime="application/pdf",
        type="primary"
    )

except Exception as error:

    st.error(
        f"PDF generation failed: {error}"
    )


# Footer
st.divider()

st.caption(
    "PlagiScan AI 4.0 | Advanced Content Analysis"
)