def extract(papers):
    summaries = []
    for paper in papers:
        abstract = paper.get("abstract", "")
        title = paper.get("title", "Untitled")
        url = paper.get("url", "#")

        # Simple placeholder summary logic
        summary = abstract.strip()[:500] + "..." if len(abstract) > 500 else abstract

        summaries.append({
            "title": title,
            "summary": summary,
            "url": url
        })
    return summaries