import argparse
from modules.literature import LiteratureResearcher
from modules.experiment import ExperimentAnalyzer
from modules.latex_helper import LaTeXGenerator

def main():
    parser = argparse.ArgumentParser(description="学术论文全流程辅助 Agent")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # 文献调研
    lit_parser = subparsers.add_parser("literature", help="学术文献自动检索与总结")
    lit_parser.add_argument("--query", required=True, help="搜索关键词")
    lit_parser.add_argument("--max", type=int, default=10, help="最大文献数量")

    # 实验分析
    exp_parser = subparsers.add_parser("experiment", help="实验数据可视化分析")
    exp_parser.add_argument("--data", required=True, help="实验数据CSV路径")
    exp_parser.add_argument("--x", required=True, help="X轴字段")
    exp_parser.add_argument("--y", required=True, help="Y轴字段")

    # LaTeX论文生成
    tex_parser = subparsers.add_parser("latex", help="自动生成LaTeX论文模板")
    tex_parser.add_argument("--title", required=True, help="论文标题")
    tex_parser.add_argument("--author", required=True, help="作者名称")
    tex_parser.add_argument("--abstract", required=True, help="论文摘要")
    tex_parser.add_argument("--output", default="paper.tex", help="输出文件路径")

    args = parser.parse_args()

    if args.command == "literature":
        agent = LiteratureResearcher()
        agent.search(args.query, args.max)
        agent.save_report("literature_report.md")
        print("✅ 文献调研报告已生成：literature_report.md")

    elif args.command == "experiment":
        agent = ExperimentAnalyzer(args.data)
        agent.plot_curve(args.x, args.y, "experiment_result.png")
        print("✅ 实验图表已生成：experiment_result.png")

    elif args.command == "latex":
        agent = LaTeXGenerator()
        agent.generate_paper(args.title, args.author, args.abstract, args.output)
        print(f"✅ LaTeX论文已生成：{args.output}")

if __name__ == "__main__":
    main()