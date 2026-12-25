"""Recounts every AI answer figure in this case study from data/answers.csv and redraws chart.svg.

Run: python3 recount.py      (Python 3.9 or newer, nothing to install)
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENGINES = ["ChatGPT", "Gemini", "Google AI Overviews", "Perplexity"]


def load():
    with open(HERE / "data" / "answers.csv", encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r["group"] == "counted"]


def total(rows, column):
    return sum(int(r[column]) for r in rows)


def rivals(rows):
    return Counter(b for r in rows for b in r["brands_named_in_order"].split("; ") if b and b != "Calendly")


def chart(rows):
    ink, soft, named_c, linked_c = "#16181D", "#5B6270", "#B9C6FF", "#2F55F0"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 430" font-family="Inter,Helvetica,Arial,sans-serif" role="img" '
           'aria-label="Answers that named Calendly and answers that linked to calendly.com, by engine">',
           '<rect width="900" height="430" rx="14" fill="#FFFFFF"/>',
           f'<text x="40" y="52" font-size="24" font-weight="700" fill="{ink}">AI names Calendly far more often than it links to it</text>',
           f'<text x="40" y="80" font-size="15" fill="{soft}">35 answers per engine, 7 buyer questions, United States, 24 December 2026</text>',
           f'<rect x="40" y="100" width="14" height="14" rx="3" fill="{named_c}"/><text x="62" y="112" font-size="14" fill="{ink}">Named Calendly</text>',
           f'<rect x="190" y="100" width="14" height="14" rx="3" fill="{linked_c}"/><text x="212" y="112" font-size="14" fill="{ink}">Linked to calendly.com</text>']
    for i, engine in enumerate(ENGINES):
        part = [r for r in rows if r["engine"] == engine]
        y = 145 + i * 69
        out.append(f'<text x="40" y="{y + 28}" font-size="16" font-weight="600" fill="{ink}">{engine}</text>')
        for j, (column, colour) in enumerate((("named", named_c), ("linked", linked_c))):
            n = total(part, column)
            width = 560 * n / len(part)
            top = y + j * 24
            if n:
                out.append(f'<rect x="225" y="{top}" width="{width:.0f}" height="20" rx="4" fill="{colour}"/>')
            out.append(f'<text x="{225 + width + 10:.0f}" y="{top + 15}" font-size="14" font-weight="600" fill="{ink}">{n} of {len(part)}</text>')
    return "\n".join(out + ["</svg>"]) + "\n"


def main():
    rows = load()
    print(f"All: {len(rows)} answers, named {total(rows, 'named')}, first {total(rows, 'named_first')}, linked {total(rows, 'linked')}")
    for key in ("engine", "question"):
        print(f"\nBy {key}")
        for value in dict.fromkeys(r[key] for r in rows):
            part = [r for r in rows if r[key] == value]
            print(f"  {value}: named {total(part, 'named')}, first {total(part, 'named_first')}, "
                  f"linked {total(part, 'linked')} of {len(part)}; rivals {rivals(part).most_common(2)}")
    print("\nRivals named most:", rivals(rows).most_common(5))
    (HERE / "chart.svg").write_text(chart(rows), encoding="utf-8")


if __name__ == "__main__":
    main()
