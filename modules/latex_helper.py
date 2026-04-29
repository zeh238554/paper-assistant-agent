from jinja2 import Environment, FileSystemLoader
import os

class LaTeXGenerator:
    def __init__(self):
        self.template_path = os.path.join(os.path.dirname(__file__), "../templates")

    def generate_paper(self, title, author, abstract, output):
        env = Environment(loader=FileSystemLoader(self.template_path))
        template = env.get_template("computer_journal.tex")
        content = template.render(
            title=title,
            author=author,
            abstract=abstract,
            date=r"\today"
        )
        with open(output, "w", encoding="utf-8") as f:
            f.write(content)