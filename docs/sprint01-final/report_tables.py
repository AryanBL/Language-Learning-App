"""Turn the checked-in endpoint and acceptance tables into editable LaTeX inputs."""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
ESCAPES = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_", "$": r"\$", "{": r"\{", "}": r"\}"}


def rows(name):
    lines = (OUT / name).read_text().splitlines()
    table = [line.strip().strip("|").split("|") for line in lines if line.startswith("|")]
    return [[cell.strip() for cell in row] for row in table[:1] + table[2:]]


def escape(text):
    return "".join(ESCAPES.get(char, char) for char in text)


def code(text):
    parts = re.split(r"(?<=[/_.:\-,])|(?<=[a-z])(?=[A-Z])", text)
    return r"\allowbreak ".join(r"\texttt{" + escape(part) + "}" for part in parts if part)


def tex(cell):
    pieces = re.split(r"(`[^`]+`)", cell)
    return "".join(
        code(piece[1:-1]) if piece.startswith("`") else escape(piece)
        for piece in pieces
    )


def write_table(output, table, columns, chunk):
    header, *body = table
    blocks = []
    for start in range(0, len(body), chunk):
        block = [
            r"\medskip{\small",
            r"\begin{tabularx}{\linewidth}{" + columns + "}",
            r"\toprule",
            " & ".join(map(tex, header)) + r" \\",
            r"\midrule",
        ]
        for row in body[start:start + chunk]:
            if output == "Routes.tex":
                method, endpoint = row[0].split(" ", 1)
                route = endpoint.strip("`")
                row_tex = [method + " " + code(route), *(tex(cell) for cell in row[1:])]
            else:
                row_tex = [tex(cell) for cell in row]
            block.append(" & ".join(row_tex) + r" \\[.35em]")
        block.extend([r"\bottomrule", r"\end{tabularx}}\par"])
        blocks.append("\n".join(block))
    (OUT / output).write_text("\n\n".join(blocks) + "\n")


if __name__ == "__main__":
    write_table("Routes.tex", rows("API.md"), r"p{.40\linewidth}YY", 8)
    write_table("Acceptance.tex", rows("Acceptance.md"), r"YYYp{.14\linewidth}Y", 5)
