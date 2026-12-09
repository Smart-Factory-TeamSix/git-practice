"""notebooks/ 폴더의 개인 노트북을 main.ipynb 하나로 합칩니다.

사용법 (레포 맨 위 폴더에서):
    pip install nbformat
    python tools/merge_notebooks.py

- notebooks/ 안에서 숫자로 시작하는 .ipynb를 파일 이름 순서대로 합칩니다.
- 00_template.ipynb는 건너뜁니다.
- "setup" 태그가 붙은 공통 셀은 맨 앞에 한 번만 넣습니다.
- 출력 결과는 지우고 합칩니다. 합친 뒤 main.ipynb를 위에서부터 다시 실행하세요.
"""
import uuid
from pathlib import Path

import nbformat as nbf

NOTEBOOK_DIR = Path("notebooks")
OUTPUT = Path("main.ipynb")


def is_setup(cell):
    return "setup" in cell.get("metadata", {}).get("tags", [])


def clean(cell):
    # 실행 번호와 출력 결과를 지워 파일을 가볍게 만듭니다.
    if cell.cell_type == "code":
        cell.outputs = []
        cell.execution_count = None
    cell["id"] = uuid.uuid4().hex[:8]  # 여러 노트북을 합쳐도 셀 id가 겹치지 않게 새로 부여
    return cell


def demote_headings(cell):
    # 개인 노트북의 제목(#)을 한 단계 낮춰 main.ipynb 목차가 정리되게 합니다.
    if cell.cell_type == "markdown":
        cell.source = "\n".join(
            "#" + line if line.startswith("#") else line
            for line in cell.source.split("\n")
        )
    return cell


def main():
    files = sorted(
        p for p in NOTEBOOK_DIR.glob("*.ipynb")
        if p.name[0].isdigit() and not p.name.startswith("00_")
    )
    if not files:
        print("합칠 노트북이 없습니다. notebooks/ 폴더를 확인하세요.")
        return

    merged = nbf.v4.new_notebook()
    merged.cells.append(nbf.v4.new_markdown_cell(
        "# 설비 고장 데이터 분석 결과 (main)\n\n"
        "Smart-Factory-TeamSix 팀원별 분석을 하나로 모은 노트북입니다.\n\n"
        "| 순서 | 파일 |\n|---|---|\n"
        + "\n".join(f"| {i} | `{p.name}` |" for i, p in enumerate(files, 1))
    ))

    setup_added = False
    for path in files:
        nb = nbf.read(path, as_version=4)
        setup_cells = [c for c in nb.cells if is_setup(c)]
        body_cells = [c for c in nb.cells if not is_setup(c)]

        if not setup_added and setup_cells:
            merged.cells.extend(clean(c) for c in setup_cells)
            setup_added = True

        merged.cells.append(nbf.v4.new_markdown_cell(f"---\n\n출처 파일: `{path.name}`"))
        merged.cells.extend(demote_headings(clean(c)) for c in body_cells)
        print(f"추가: {path.name} (셀 {len(body_cells)}개)")

    merged.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    nbf.write(merged, OUTPUT)
    print(f"완료: {OUTPUT} (노트북 {len(files)}개)")


if __name__ == "__main__":
    main()
