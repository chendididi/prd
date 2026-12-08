#!/usr/bin/env python3
"""把 review.json 渲染成单文件 HTML 报告。

用法：python render_report.py review.json review-report.html [report-template.html]
模板默认取本脚本同目录下的 report-template.html。
"""
import html
import json
import pathlib
import re
import sys

SEVERITIES = {"Blocker", "Critical", "Major", "Minor", "Question"}
REQUIRED_TOP = ("title", "verdict", "reason", "findings")
REQUIRED_FINDING = ("id", "severity", "module", "type", "title")


def main():
    if len(sys.argv) < 3:
        sys.exit("用法：python render_report.py review.json review-report.html [report-template.html]")
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    tpl = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else pathlib.Path(__file__).with_name("report-template.html")

    data = json.loads(src.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED_TOP if k not in data]
    if missing:
        sys.exit("review.json 缺少顶层字段：" + "、".join(missing))
    for f in data["findings"]:
        gap = [k for k in REQUIRED_FINDING if not f.get(k)]
        if gap:
            sys.exit(f"发现 {f.get('id', '?')} 缺少字段：" + "、".join(gap))
        if f["severity"] not in SEVERITIES:
            sys.exit(f"发现 {f['id']} 的 severity 必须是 {', '.join(sorted(SEVERITIES))} 之一")

    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = tpl.read_text(encoding="utf-8")
    page = re.sub(r'(<script id="data" type="application/json">)(.*?)(</script>)',
                  lambda m: m.group(1) + blob + m.group(3), page, count=1, flags=re.S)
    page = re.sub(r"<title>.*?</title>", lambda m: "<title>" + html.escape(data["title"]) + "</title>", page, count=1)
    out.write_text(page, encoding="utf-8")
    print(f"已生成 {out}（{len(data['findings'])} 条发现）")


if __name__ == "__main__":
    main()
