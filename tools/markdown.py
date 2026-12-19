"""Write a Markdown twin next to every HTML page in site/ (index.html -> index.md).

Run from the repo root after editing any page:
    uv run --with markdownify --with beautifulsoup4 python tools/markdown.py

Only <main> is converted, plus the footer contact links. Anything aria-hidden (the ASCII art) is dropped, so agents
get the same facts a screen reader does.
"""

import re
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
ORIGIN = "https://shahshlok.com"
SKIP = {"404.html"}


def convert(page: Path) -> str:
    soup = BeautifulSoup(page.read_text(), "html.parser")
    for node in soup.select('[aria-hidden="true"], .skip-link'):
        node.decompose()
    for svg in soup.select('svg[role="img"]'):
        # Diagrams: keep their description, not the mashed-together label text.
        p = soup.new_tag("p")
        p.string = "[Diagram] " + svg.get("aria-label", "")
        svg.replace_with(p)
    main = soup.find("main")
    for dl in main.find_all("dl"):  # Pandoc-style ":" lists are not portable Markdown
        ul = soup.new_tag("ul")
        for dt in dl.find_all("dt"):
            li = soup.new_tag("li")
            strong = soup.new_tag("strong")
            strong.string = dt.get_text(strip=True) + ":"
            li.append(strong)
            li.append(" ")
            for child in list(dt.find_next_sibling("dd").contents):
                li.append(child)
            ul.append(li)
        dl.replace_with(ul)
    title = soup.title.get_text(strip=True)
    canonical = soup.find("link", rel="canonical")
    url = canonical["href"] if canonical else ORIGIN + "/" + str(page.relative_to(SITE).parent) + "/"
    description = soup.find("meta", attrs={"name": "description"})
    for th in main.select("table.logbook th"):  # "Craft: BlueDot Impact" misleads agents
        if th.get_text(strip=True).lower() in ("aircraft", "craft"):
            th.string = "With"
    body = markdownify(str(main), heading_style="ATX", bullets="-", strip=["time"])
    footer = soup.find("footer")
    if footer and footer.find("p"):  # contact links live outside <main>
        links = [f"- [{a.get_text(strip=True)}]({a['href']})" for a in footer.find("p").find_all("a")]
        body += "\n\n## Contact\n\n" + "\n".join(links)
    body = re.sub(r"\]\(/", f"]({ORIGIN}/", body)  # absolute links travel better
    body = re.sub(r"[ \t]+\n", "\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    front = [f"<!-- {title} -->", f"<!-- Canonical: {url} -->"]
    if description:
        front.append(f"<!-- Summary: {description['content']} -->")
    return "\n".join(front) + "\n\n" + body + "\n"


def main() -> None:
    for page in sorted(SITE.rglob("*.html")):
        if page.name in SKIP:
            continue
        out = page.with_suffix(".md")
        out.write_text(convert(page))
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
