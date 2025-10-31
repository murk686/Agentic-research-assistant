from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
import os

def generate_pptx(summaries, level, visuals=None, image_path="histogram.png"):
    prs = Presentation()
    title_slide_layout = prs.slide_layouts[0]
    content_slide_layout = prs.slide_layouts[1]

    # 🧠 Title Slide
    slide = prs.slides.add_slide(title_slide_layout)
    slide.shapes.title.text = f"Agentic Research Summary ({level} Level)"
    slide.placeholders[1].text = f"Total Papers: {len(summaries)}"

    # 📄 One Slide per Paper
    for item in summaries:
        slide = prs.slides.add_slide(content_slide_layout)
        slide.shapes.title.text = item["title"]
        body = slide.placeholders[1]
        body.text = (
            f"{item['summary']}\n\n"
            f"👥 Authors: {', '.join(item['authors'])}\n"
            f"📅 Published: {item['published']}\n"
            f"🔗 Read more: {item['url']}"
        )

    # 📊 Histogram Slide
    if visuals:
        if not os.path.exists(image_path):
            with open(image_path, "wb") as f:
                f.write(visuals)
        slide = prs.slides.add_slide(content_slide_layout)
        slide.shapes.title.text = "Publication Year Histogram"
        left = Inches(1)
        top = Inches(1.5)
        slide.shapes.add_picture(image_path, left, top, width=Inches(7))

    # 💾 Save to disk
    filename = f"agentic_summary_{level.lower()}.pptx"
    prs.save(filename)
    return filename