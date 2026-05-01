
def draw(graph, output_path="graph.html"):
    # 最简单的 HTML 生成
    mermaid_code = graph.get_graph().draw_mermaid()

    simple_html = f"""
    <html>
    <head><title>Graph</title></head>
    <body>
        <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
        <div class="mermaid">{mermaid_code}</div>
        <script>mermaid.initialize({{startOnLoad:true}});</script>
    </body>
    </html>
    """

    with open(output_path, "w+", encoding="utf-8") as f:
        f.write(simple_html)