"""
台灣姓氏排名 Flask 網頁應用程式
"""

import json
from flask import Flask, render_template

from api import get_api

app = Flask(__name__)


@app.route("/")
def index():
    """首頁：顯示姓氏排名圖表與表格"""
    names, nums, ranks, years = get_api()
    n = len(names)
    
    current_year = years[0] if years else "N/A"

    # 取前 10 名用於圖表顯示
    chart_names = names[:10] if len(names) >= 10 else names
    chart_nums = nums[:10] if len(nums) >= 10 else nums

    return render_template(
        "index.html",
        ranks=ranks,
        names=names,
        nums=nums,
        years=years,
        current_year=current_year,
        n=n,
        chart_names=json.dumps(chart_names, ensure_ascii=False),
        chart_nums=json.dumps(chart_nums),
    )


if __name__ == "__main__":
    app.run(debug=True)