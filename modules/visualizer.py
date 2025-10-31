import matplotlib.pyplot as plt
import io

def create(papers):
    years = [paper.get("year") for paper in papers if isinstance(paper.get("year"), int)]
    if not years:
        years = [2020]  # fallback year

    fig, ax = plt.subplots()
    ax.hist(years, bins=len(set(years)))
    ax.set_title("Publication Year Distribution")
    ax.set_xlabel("Year")
    ax.set_ylabel("Count")

    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    buf.seek(0)
    return buf.getvalue()  # ✅ Return raw bytes