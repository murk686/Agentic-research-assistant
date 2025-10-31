from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os
import io
import datetime
from PIL import Image

def set_font(run, bold=False, size=12, color=(255, 255, 255)):
    run.font.bold = bold
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(*color)


def generate_docx(papers, level="Beginner", visuals=None, logo_path="assets/logo.png"):
    """
    Generates a DOCX report that includes a logo, papers, and visual charts.
    Handles BytesIO, PIL images, and file paths without writing temporary files.
    """
    doc = Document()

    # 🔹 Add logo if available
    if logo_path and os.path.exists(logo_path):
        try:
            doc.add_picture(logo_path, width=Inches(1.4))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        except Exception as e:
            print(f"⚠️ Could not load logo: {e}")
    else:
        print(f"⚠️ Logo not found at {logo_path}")

    # 🔹 Title
    title = doc.add_paragraph()
    run = title.add_run(f"🧠 Agentic Research Summary ({level} Level)")
    set_font(run, bold=True, size=18, color=(0, 102, 204))
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 🔹 Papers Count
    para = doc.add_paragraph()
    run = para.add_run(f"📊 Total Papers Analyzed: {len(papers)}")
    set_font(run, bold=True, size=12, color=(0, 128, 255))
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    doc.add_paragraph()

    # 🔹 Loop through papers
    for i, paper in enumerate(papers, 1):
        # Title
        p_title = doc.add_paragraph()
        run = p_title.add_run(f"{i}. {paper.get('title', 'Untitled Paper')}")
        set_font(run, bold=True, size=14, color=(0, 76, 153))

        # Summary
        doc.add_paragraph("🟢 Summary:").runs[0].bold = True
        abstract = paper.get("summary", "No summary available.")
        doc.add_paragraph(abstract)

        # Metadata
        meta = doc.add_paragraph()
        run = meta.add_run("🔗 Read more: ")
        set_font(run, bold=True, color=(0, 128, 255))
        meta.add_run(paper.get("url", "N/A"))

        run = meta.add_run("\n👥 Authors: ")
        set_font(run, bold=True, color=(0, 128, 255))
        meta.add_run(", ".join(paper.get("authors", ["Unknown"])))

        run = meta.add_run("\n📅 Published: ")
        set_font(run, bold=True, color=(0, 128, 255))
        meta.add_run(paper.get("published", "Unknown"))

        # Separator
        sep = doc.add_paragraph("―" * 45)
        sep.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # 🔹 Add visuals directly
    if visuals:
        doc.add_paragraph("📈 Visual Insights").runs[0].bold = True
        for idx, visual in enumerate(visuals if isinstance(visuals, list) else [visuals], 1):
            try:
                img_bytes = None

                # Handle raw bytes
                if isinstance(visual, bytes):
                    img_bytes = io.BytesIO(visual)

                # Handle BytesIO
                elif isinstance(visual, io.BytesIO):
                    visual.seek(0)
                    img_bytes = visual

                # Handle PIL Image
                elif isinstance(visual, Image.Image):
                    img_bytes = io.BytesIO()
                    visual.save(img_bytes, format="PNG")
                    img_bytes.seek(0)

                # Handle file path
                elif isinstance(visual, str) and os.path.exists(visual):
                    with open(visual, "rb") as f:
                        img_bytes = io.BytesIO(f.read())

                # Add picture if valid
                if img_bytes:
                    doc.add_picture(img_bytes, width=Inches(5))
                    doc.add_paragraph(f"Figure {idx}")
                else:
                    doc.add_paragraph(f"(⚠️ Skipped invalid visual: {type(visual).__name__})")

            except Exception as e:
                doc.add_paragraph(f"(⚠️ Error adding visual {idx}: {e})")

    # 🔹 Footer
    footer = doc.add_paragraph()
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("\n© 2025 Murk Channa — Agentic Research Assistant\nBuilt with Streamlit 🚀")
    set_font(run, size=10, color=(128, 128, 128))

    # 🔹 Save output file
    filename = f"agentic_summary_{level.lower()}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    output_path = os.path.join(os.getcwd(), filename)
    doc.save(output_path)
    print(f"✅ DOCX generated successfully: {output_path}")

    return output_path
