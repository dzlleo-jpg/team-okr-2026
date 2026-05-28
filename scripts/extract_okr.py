#!/usr/bin/env python3
"""
从团队 OKR Excel 提取结构化 JSON。

用法:
    python3 scripts/extract_okr.py data/团队OKR-2026-05-22.xlsx
    python3 scripts/extract_okr.py /path/to/new-excel.xlsx -o data/current-okr.json
"""

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("需要 openpyxl: pip3 install openpyxl")


def parse_sheet_name(name):
    """从工作表名解析周次和日期，如 'W11 (2026-03-09)'"""
    m = re.match(r"(W\d+)\s*\((\d{4}-\d{2}-\d{2})\)", name)
    if not m:
        return None, None
    return m.group(1), m.group(2)


def parse_progress(val):
    """将进度值统一为浮点数"""
    if val is None:
        return 0.0
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip().rstrip("%")
    try:
        return float(s)
    except ValueError:
        return 0.0


def extract_project_id(title):
    """从项目标题提取编号，如 '01. xxx' -> 'O1'"""
    m = re.match(r"(\d{1,2})\.", str(title).strip())
    if m:
        return "O" + str(int(m.group(1)))
    return None


def extract_workbook(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = []
    weeks = []
    projects_seen = {}

    for sheet_name in wb.sheetnames:
        week, date = parse_sheet_name(sheet_name)
        if not week or not date:
            continue
        weeks.append({"label": sheet_name, "week": week, "date": date})
        month = date[:7]

        ws = wb[sheet_name]
        current_project_title = None
        current_project_id = None
        current_project_progress = 0.0

        for row in ws.iter_rows(min_row=2, values_only=True):
            col_a = row[0] if len(row) > 0 else None
            col_b = row[1] if len(row) > 1 else None
            col_c = row[2] if len(row) > 2 else None
            col_d = row[3] if len(row) > 3 else None
            col_e = row[4] if len(row) > 4 else None
            col_f = row[5] if len(row) > 5 else None
            col_g = row[6] if len(row) > 6 else None

            if col_a and str(col_a).strip():
                pid = extract_project_id(col_a)
                if pid:
                    current_project_id = pid
                    current_project_title = str(col_a).strip()
                    current_project_progress = parse_progress(col_d)
                    if pid not in projects_seen:
                        projects_seen[pid] = set()
                    projects_seen[pid].add(current_project_title)
                continue

            if col_b and str(col_b).strip() and current_project_id:
                rows.append({
                    "week": week,
                    "date": date,
                    "month": month,
                    "projectId": current_project_id,
                    "projectTitle": current_project_title,
                    "projectProgress": current_project_progress,
                    "task": str(col_b).strip(),
                    "owner": str(col_c).strip() if col_c else "",
                    "progress": parse_progress(col_d),
                    "status": str(col_e).strip() if col_e else "",
                    "thisWeek": str(col_f).strip() if col_f else "",
                    "lastWeek": str(col_g).strip() if col_g else "",
                })

    wb.close()

    projects = []
    for pid in sorted(projects_seen.keys(), key=lambda x: int(x[1:])):
        projects.append({"id": pid, "titles": sorted(projects_seen[pid])})

    months = sorted(set(r["month"] for r in rows))

    return {
        "source": str(Path(path).resolve()),
        "generatedFrom": Path(path).name,
        "coverage": {
            "weeks": [w["label"] for w in weeks],
            "latestDate": weeks[-1]["date"] if weeks else "",
            "months": months,
        },
        "projects": projects,
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description="从团队 OKR Excel 提取 JSON")
    parser.add_argument("excel", help="Excel 文件路径")
    parser.add_argument("-o", "--output", default=None, help="输出 JSON 路径（默认 data/current-okr.json）")
    args = parser.parse_args()

    excel_path = Path(args.excel)
    if not excel_path.exists():
        sys.exit(f"文件不存在: {excel_path}")

    data = extract_workbook(str(excel_path))

    if args.output:
        out_path = Path(args.output)
    else:
        out_path = Path(__file__).parent.parent / "data" / "current-okr.json"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"已生成: {out_path}")
    print(f"  周次: {len(data['coverage']['weeks'])}")
    print(f"  项目: {len(data['projects'])}")
    print(f"  数据行: {len(data['rows'])}")


if __name__ == "__main__":
    main()
