import arxiv

def fetch(topic, max_results=5):
    client = arxiv.Client()
    search = arxiv.Search(
        query=topic,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.Relevance
    )
    papers = []
    for result in client.results(search):
        authors = [author.name for author in result.authors]
        published = result.published.strftime("%Y-%m-%d")  # Full date
        papers.append({
            "title": result.title,
            "abstract": result.summary,
            "url": result.entry_id,
            "authors": authors,
            "published": published,
            "year": result.published.year
        })
    return papers

# Optional test block
if __name__ == "__main__":
    papers = fetch("AI in education", max_results=2)
    for paper in papers:
        print(f"📄 {paper['title']}")
        print(f"👥 Authors: {', '.join(paper['authors'])}")
        print(f"📅 Published: {paper['published']}")