import streamlit as st
import io
import os
from PIL import Image, UnidentifiedImageError
from difflib import get_close_matches
from modules import paper_search_arxiv as paper_search
from modules import summarizer
from modules import visualizer
from modules import doc_slide_generator
from modules.doc_slide_generator import generate_pptx
from modules import level_adapter
from modules import docx_generator
from modules import pptx_generator

# ✅ App Config
# Page configuration
st.set_page_config(page_title="Agentic Research Assistant", page_icon="🧠", layout="wide")

# ✅ Dark Mode Toggle
dark_mode = st.sidebar.checkbox("🌙 Enable Dark Mode")

# ✅ Custom CSS
if dark_mode:
    st.markdown("""
        <style>
        body, html {
            background-color: #1E1E1E;
            color: #E0E0E0;
        }
        .summary-box {
            background-color: #2C2C2C;
            color: #E0E0E0;
            box-shadow: 0 2px 6px rgba(255,255,255,0.1);
        }
        h1, h2, h3 {
            color: #F39C12;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        html, body {
            font-family: 'Segoe UI', sans-serif;
            background-color: #F4F6F7;
        }
        h1, h2, h3 {
            color: #2E86C1;
        }
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }
        .summary-box {
            background-color: #ffffff;
            border-radius: 10px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        }
        .summary-title {
            font-size: 20px;
            font-weight: bold;
            color: #2E86C1;
            margin-bottom: 10px;
        }
        .meta {
            font-size: 14px;
            color: #555;
            margin-bottom: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

# ✅ Sidebar UI
logo_path = "assets/logo.png"

if os.path.exists(logo_path):
    st.sidebar.image(logo_path, width=120, caption="Agentic Research Assistant")
else:
    st.sidebar.warning("⚠️ Logo image not found.")

level = st.sidebar.selectbox("Student Level", ["Beginner", "Intermediate", "Advanced"])
show_original = st.sidebar.checkbox("📜 Show original abstract")
output_format = st.sidebar.radio("Output Format", ["Markdown", "Document", "Slide Deck"])
max_results = st.sidebar.slider("Number of papers", 1, 10, 3)
demo_mode = st.sidebar.checkbox("🎥 Enable Demo Mode")

# ✅ Main UI
header_bg = "#2E86C1" if not dark_mode else "#1B263B"
text_color = "white" if not dark_mode else "#E0E0E0"
if os.path.exists(logo_path):
    st.image(logo_path, width=100)

st.markdown(f"""
    <div style='text-align:center;background-color:{header_bg};padding:20px;border-radius:12px;margin-bottom:25px'>
        <h1 style='color:{text_color};margin-bottom:5px;'>🧠 Agentic Research Assistant</h1>
        <p style='color:{text_color};font-size:16px;'>Transforming papers into digestible insights for educators</p>
    </div>
""", unsafe_allow_html=True)
# ✅ Topic Input and Generate Button
topic = st.text_input("Enter topic or keywords")

if demo_mode and not topic:
    topic = "AI in Education"
    st.info("🎬 Demo Mode: Using sample topic 'AI in Education'")

if st.button("Generate"):
    if not topic:
        st.warning("Please enter a topic to begin.")
    else:
        # 🔍 Paper Search
        with st.spinner("🔍 Searching papers..."):
            st.write("✅ Reached: Paper Search")
            papers = paper_search.fetch(topic, max_results=max_results)
            st.write(f"✅ Fetched {len(papers)} papers")

        # 🧠 Summarization
        with st.spinner("🧠 Summarizing insights..."):
            st.write("✅ Reached: Summarizer")
            summaries = summarizer.extract(papers)

        # 🎓 Level Adaptation with Fuzzy Matching
        with st.spinner("🎓 Adapting to level..."):
            st.write("✅ Reached: Level Adapter")
            adapted_summaries = []
            for summary in summaries:
                summary_title = summary["title"].lower()
                paper = next((p for p in papers if p["title"] == summary["title"]), None)
                if not paper:
                    matches = get_close_matches(summary["title"], [p["title"] for p in papers], n=1, cutoff=0.6)
                    if matches:
                        paper = next(p for p in papers if p["title"].lower() == matches[0])
                if paper:
                    adapted_summaries.append({
                        "title": summary["title"],
                        "summary": level_adapter.adapt(summary["summary"], level),
                        "url": summary["url"],
                        "authors": paper.get("authors", ["Unknown"]),
                        "published": paper.get("published", "Unknown")
                    })
                else:
                    st.warning(f"⚠️ No matching paper found for summary: {summary['title']}")

        # 📊 Visualization
        with st.spinner("📊 Generating visuals..."):
            st.write("✅ Reached: Visualizer")
            visuals = visualizer.create(papers)
            if isinstance(visuals, io.BytesIO):
                visuals = visuals.getvalue()
            st.image(visuals, caption="Publication Year Histogram", use_container_width=True)

        # 📊 Sidebar Histogram Preview
        with st.sidebar:
            st.markdown("📊 Publication Year Distribution")
            st.image(visuals, use_column_width=True)

        # 📝 Display Summaries
        for item in adapted_summaries:
            st.markdown("<div class='summary-box'>", unsafe_allow_html=True)
            st.markdown(f"<div class='summary-title'>📄 {item['title']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='meta'>👥 <b>Authors:</b> {', '.join(item['authors'])}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='meta'>📅 <b>Published:</b> {item['published']}</div>", unsafe_allow_html=True)

            if show_original:
                tab1, tab2 = st.tabs(["🧠 Adapted Summary", "📜 Original Abstract"])
                with tab1:
                    st.markdown(item["summary"])
                    st.markdown(f"[🔗 Read more]({item['url']})")
                with tab2:
                    original = next(p["abstract"] for p in papers if p["title"] == item["title"])
                    st.markdown(original)
            else:
                st.markdown("🧠 **Adapted Summary:**")
                st.markdown(item["summary"])
                st.markdown(f"[🔗 Read more]({item['url']})")

            st.markdown("</div>", unsafe_allow_html=True)

        # 🧵 Compose Output
        with st.spinner("📝 Composing output..."):
            st.write("✅ Reached: Output Composer")
            if output_format == "Markdown":
                output = "\n\n".join([
                    f"### {item['title']}\n\n**Authors:** {', '.join(item['authors'])}\n\n"
                    f"**Published:** {item['published']}\n\n{item['summary']}\n\n[🔗 Read more]({item['url']})"
                    for item in adapted_summaries
                ])
                st.code(output[:800] + "..." if len(output) > 800 else output)
                st.download_button(
                    label="📥 Download Markdown File",
                    data=output,
                    file_name=f"{topic}_{level}.md",
                    mime="text/markdown"
                )

            elif output_format == "Document":
                docx_file = docx_generator.generate_docx(adapted_summaries, level, visuals)
                with open(docx_file, "rb") as f:
                    st.download_button(
                        label="📥 Download Word Document",
                        data=f,
                        file_name=os.path.basename(docx_file),
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )
            elif output_format == "Slide Deck":
                pptx_file = pptx_generator.generate_pptx(adapted_summaries, level, visuals)
                with open(pptx_file, "rb") as f:
                    st.download_button(
                        label="📥 Download Slide Deck",
                        data=f,
                        file_name=os.path.basename(pptx_file),
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
                    )

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align:center;color:#888'><p>© 2025 Murk Channa — GenAI Developer</p>
        <img src='https://img.shields.io/badge/Built%20with-Streamlit-blue?logo=streamlit'>
    </div>
""", unsafe_allow_html=True)
