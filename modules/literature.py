import arxiv
from datetime import datetime

class LiteratureResearcher:
    def __init__(self):
        self.client = arxiv.Client()
        self.papers = []

    def search(self, query, max_results=10):
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate
        )
        self.papers = list(self.client.results(search))

    def save_report(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# 文献调研报告\n生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
            for idx, paper in enumerate(self.papers, 1):
                f.write(f"## {idx}. {paper.title}\n")
                f.write(f"👤 作者：{', '.join([a.name for a in paper.authors])}\n")
                f.write(f"📅 发表：{paper.published.strftime('%Y-%m-%d')}\n")
                f.write(f"🔗 链接：{paper.entry_id}\n")
                f.write(f"📝 摘要：{paper.summary[:300]}...\n\n")