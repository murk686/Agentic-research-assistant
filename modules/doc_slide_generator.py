from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os, io, traceback

print("✅ Using FINAL styled pptx_generator.py")

def generate_pptx(adapted_summaries, level, visuals=None):
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    # 🎨 Dark theme colors
    colors = {
        "background": RGBColor(20, 20, 40),
        "primary": RGBColor(100, 180, 255),
        "accent": RGBColor(255, 140, 0),
        "text": RGBColor(240, 240, 240),
        "footer": RGBColor(180, 180, 180),
    }

    def add_footer(slide):
        box = slide.shapes.add_textbox(Inches(0), Inches(7.0), Inches(13.33), Inches(0.4))
        tf = box.text_frame
        tf.text = "© 2025 Murk Channa — Agentic Research Assistant"
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.size = Pt(12)
        p.font.color.rgb = colors["footer"]

    # 🏠 Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = colors["background"]

    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11.3), Inches(1.5))
    tf = title_box.text_frame
    tf.text = "Agentic Research Assistant"
    p = tf.paragraphs[0]
    p.font.size = Pt(52)
    p.font.bold = True
    p.font.color.rgb = colors["primary"]
    p.alignment = PP_ALIGN.CENTER

    subtitle = tf.add_paragraph()
    subtitle.text = f"Research Summary for {level.capitalize()} Learners"
    subtitle.font.size = Pt(26)
    subtitle.font.color.rgb = colors["accent"]
    subtitle.alignment = PP_ALIGN.CENTER

    add_footer(slide)

    # 📊 Visualization Slide
    if visuals:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = colors["background"]

        title = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(11.3), Inches(1))
        tft = title.text_frame
        tft.text = "📊 Research Data Visualization"
        p = tft.paragraphs[0]
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = colors["primary"]

        try:
            if isinstance(visuals, (bytes, bytearray)):
                slide.shapes.add_picture(io.BytesIO(visuals), Inches(2), Inches(1.8), Inches(9.5), Inches(4.5))
            elif isinstance(visuals, str) and os.path.exists(visuals):
                slide.shapes.add_picture(visuals, Inches(2), Inches(1.8), Inches(9.5), Inches(4.5))
        except Exception as e:
            print("⚠️ Visualization add failed:", e)

        add_footer(slide)

    # 📄 Summary Slides
    for idx, item in enumerate(adapted_summaries, 1):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        bg = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = colors["background"]

        # Title bar
        bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.33), Inches(1))
        bar.fill.solid()
        bar.fill.fore_color.rgb = colors["accent"]

        title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.2), Inches(12.5), Inches(0.8))
        tf = title_box.text_frame
        tf.text = item.get("title", f"Research {idx}")
        p = tf.paragraphs[0]
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = colors["text"]

        authors = ", ".join(item.get("authors", []))
        published = item.get("published", "Unknown")
        meta_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.3), Inches(12), Inches(0.5))
        tf = meta_box.text_frame
        tf.text = f"👥 {authors} | 📅 {published}"
        p = tf.paragraphs[0]
        p.font.size = Pt(16)
        p.font.color.rgb = colors["primary"]

        summary = item.get("summary", "No summary available")
        content_box = slide.shapes.add_textbox(Inches(0.6), Inches(2), Inches(12.1), Inches(4.8))
        tf = content_box.text_frame
        tf.text = summary
        for p in tf.paragraphs:
            p.font.size = Pt(16)
            p.font.color.rgb = colors["text"]

        link_box = slide.shapes.add_textbox(Inches(0.6), Inches(6.9), Inches(12.2), Inches(0.5))
        tf = link_box.text_frame
        tf.text = f"🔗 {item.get('url', 'N/A')}"
        p = tf.paragraphs[0]
        p.font.size = Pt(14)
        p.font.color.rgb = colors["accent"]
        p.font.underline = True

        add_footer(slide)

    output_path = os.path.join(os.getcwd(), f"agentic_summary_{level}.pptx")
    prs.save(output_path)
    print("✅ Saved presentation:", output_path)
    return output_path
