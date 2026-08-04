#!/usr/bin/env python3
"""Convert old blog Jupyter notebooks to Jekyll _posts/ markdown."""

import json, os, re, base64
from pathlib import Path

POSTS_DIR = Path(__file__).parent.parent / "_posts"
ASSETS_DIR = Path(__file__).parent.parent / "assets" / "img" / "posts"

# (slug, title, date, tags, description)
NOTEBOOK_META = {
    "systems_bio_0.ipynb": ("systems-biology-0", "Systems Biology: Lecture 0 — What is Systems Biology?", "2019-01-01", ["biology", "systems-biology", "maths"], "Lecture notes from MIT 8.591J Systems Biology. Overview, gene regulation, toggle switches, and repressilators."),
    "systems_bio_1.ipynb": ("systems-biology-1", "Systems Biology: Lecture 1 — Gene Networks", "2019-01-08", ["biology", "systems-biology"], "Gene regulatory networks, network motifs, and cellular decision-making."),
    "systems_bio_2.ipynb": ("systems-biology-2", "Systems Biology: Lecture 2", "2019-01-15", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 2."),
    "systems_bio_3.ipynb": ("systems-biology-3", "Systems Biology: Lecture 3", "2019-01-22", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 3."),
    "systems_bio_4.ipynb": ("systems-biology-4", "Systems Biology: Lecture 4", "2019-01-29", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 4."),
    "systems_bio_5.ipynb": ("systems-biology-5", "Systems Biology: Lecture 5", "2019-02-05", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 5."),
    "systems_bio_6.ipynb": ("systems-biology-6", "Systems Biology: Lecture 6", "2019-02-12", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 6."),
    "systems_bio_7.ipynb": ("systems-biology-7", "Systems Biology: Lecture 7", "2019-02-19", ["biology", "systems-biology"], "MIT 8.591J Systems Biology lecture notes, part 7."),
    "systems_bio_8.ipynb": ("systems-biology-8", "Systems Biology: Lecture 8 — Stochastic Gene Expression", "2019-02-26", ["biology", "systems-biology"], "Causes and consequences of stochastic gene expression."),
    "coalgebra_lecture_1.ipynb": ("coalgebra-1", "Coalgebra: Lecture 1", "2019-03-01", ["maths", "category-theory"], "Introduction to coalgebra — the algebraic dual of algebra."),
    "coalgebra_lecture_2.ipynb": ("coalgebra-2", "Coalgebra: Lecture 2", "2019-03-08", ["maths", "category-theory"], "Coalgebra lecture notes, part 2."),
    "secret_santa.ipynb": ("secret-santa", "The Secret Santa Problem", "2019-12-01", ["maths", "probability", "combinatorics"], "How many ways can n people exchange gifts without anyone drawing themselves?"),
    "how_I_made_this_site.ipynb": ("how-i-made-this-site", "How I Made My Original Site", "2018-12-01", ["computing", "web"], "Notes on building my original blog with Jupyter notebooks and Jinja2."),
    "bookmarks.ipynb": ("bookmarks", "Bookmarks", "2020-01-01", ["resources"], "A curated list of links I have found useful."),
    "cellular_automata.ipynb": ("cellular-automata", "Some Cellular Automata", "2019-05-01", ["maths", "computing"], "Exploring cellular automata: rule 110, Conway's Game of Life, and beyond."),
    "partitions_1.ipynb": ("partition-numbers-1", "Partition Numbers: Part 1", "2018-10-13", ["maths", "combinatorics", "number-theory"], "Counting the ways to write a number as a sum of positive integers."),
    "partitions_2.ipynb": ("partition-numbers-2", "Partition Numbers: Part 2", "2018-11-01", ["maths", "combinatorics", "number-theory"], "Partition numbers continued — generating functions and Euler's theorem."),
    "ising_model.ipynb": ("ising-model", "The Ising Model", "2019-06-01", ["physics", "maths"], "The Ising model of ferromagnetism using Monte Carlo simulation."),
    "genomics_compression.ipynb": ("genomics-compression", "Genomics and Compression", "2020-03-01", ["genomics", "bioinformatics", "computing"], "Exploring the relationship between genomic sequences and data compression."),
    "genomics_compression_2.ipynb": ("genomics-compression-2", "Genomics and Compression: Part 2", "2020-04-01", ["genomics", "bioinformatics", "computing"], "Genomics compression continued."),
    "my_labbooks.ipynb": ("lab-books", "My Lab Books", "2020-06-01", ["research", "tools"], "How I keep computational lab books using Jupyter notebooks."),
    "docker.ipynb": ("docker-notes", "Docker Notes", "2020-09-01", ["computing", "tools"], "Practical notes on using Docker for reproducible scientific computing."),
    "wget.ipynb": ("wget-cheatsheet", "wget Cheatsheet", "2020-10-01", ["computing", "tools"], "Common wget patterns for downloading data in bioinformatics."),
    "tensorflow_gpu_setup.ipynb": ("tensorflow-gpu-setup", "Setting Up TensorFlow with CUDA on Ubuntu", "2021-01-01", ["computing", "machine-learning"], "Step-by-step: TensorFlow with GPU support on Ubuntu 20.04."),
    "Using ADA (UEA tutorial).ipynb": ("ada-cluster", "How to Use the ADA HPC Cluster", "2020-11-01", ["computing", "HPC"], "Guide to using the ADA high-performance computing cluster at UEA."),
    "rdkit_environment.ipynb": ("rdkit-install", "Installing RDKit from Source", "2021-02-01", ["computing", "cheminformatics"], "How to install RDKit from source in a conda environment."),
    "css_animation_filters.ipynb": ("css-animations", "CSS Animations and Filters", "2020-07-01", ["computing", "web"], "Experimenting with CSS animations and image filter effects."),
}

MARKDOWN_META = {
    "2018-10-13-Partition-Numbers-and-Infinite-Series-Part-1.markdown": ("2018-10-13", "partition-numbers-series-1", ["maths", "combinatorics"]),
    "2018-10-13-Partition-Numbers-and-Infinite-Series-Part-2.markdown": ("2018-10-13", "partition-numbers-series-2", ["maths", "combinatorics"]),
}


def save_image(data_b64, post_slug, idx, ext, assets_dir):
    slug_dir = assets_dir / post_slug
    slug_dir.mkdir(parents=True, exist_ok=True)
    fname = f"img_{idx:03d}.{ext}"
    if isinstance(data_b64, list):
        data_b64 = "".join(data_b64)
    (slug_dir / fname).write_bytes(base64.b64decode(data_b64))
    return f"/assets/img/posts/{post_slug}/{fname}"


def convert_notebook(nb_path, slug, title, date, tags, description):
    with open(nb_path) as f:
        nb = json.load(f)

    img_idx = [0]
    lines = [
        "---",
        f'layout: post',
        f'title: "{title}"',
        f'date: {date} 00:00:00 +0000',
        f'description: "{description}"',
        f'tags: {json.dumps(tags)}',
        f'categories: []',
        "---",
        "",
    ]

    for cell in nb.get("cells", []):
        ct = cell["cell_type"]
        src = "".join(cell.get("source", []))
        if ct == "markdown":
            if src.strip():
                lines.append(src)
                lines.append("")
        elif ct == "code":
            if src.strip():
                lines.append("```python")
                lines.append(src)
                lines.append("```")
                lines.append("")
            for output in cell.get("outputs", []):
                ot = output.get("output_type", "")
                if ot == "stream":
                    text = "".join(output.get("text", []))
                    if text.strip():
                        lines.append("```")
                        lines.append(text.rstrip())
                        lines.append("```")
                        lines.append("")
                elif ot in ("execute_result", "display_data"):
                    data = output.get("data", {})
                    for mime, content in data.items():
                        if mime.startswith("image/"):
                            ext = mime.split("/")[1].replace("jpeg", "jpg")
                            img_path = save_image(content, slug, img_idx[0], ext, ASSETS_DIR)
                            img_idx[0] += 1
                            lines.append(f"![]({img_path})")
                            lines.append("")
                            break
                    else:
                        plain = data.get("text/plain", "")
                        if isinstance(plain, list):
                            plain = "".join(plain)
                        if plain.strip():
                            lines.append("```")
                            lines.append(plain.rstrip())
                            lines.append("```")
                            lines.append("")

    fname = f"{date}-{slug}.md"
    out = POSTS_DIR / fname
    out.write_text("\n".join(lines))
    return fname


def convert_markdown(md_path, date, slug, tags):
    text = md_path.read_text()
    if text.startswith("---"):
        parts = text.split("---", 2)
        fm_raw = parts[1]
        body = parts[2].strip() if len(parts) > 2 else ""
        title_m = re.search(r'title:\s*"?(.+?)"?\s*$', fm_raw, re.M)
        title = title_m.group(1).strip() if title_m else slug
    else:
        title = slug
        body = text

    body = re.sub(r'\{%.*?%\}', '', body, flags=re.DOTALL)

    lines = [
        "---",
        f'layout: post',
        f'title: "{title}"',
        f'date: {date} 00:00:00 +0000',
        f'tags: {json.dumps(tags)}',
        f'categories: []',
        "---",
        "",
        body,
    ]
    fname = f"{date}-{slug}.md"
    out = POSTS_DIR / fname
    out.write_text("\n".join(lines))
    return fname


if __name__ == "__main__":
    src_active = Path("/Users/will/Desktop/projects/blog/posts/active")
    src_wip = Path("/Users/will/Desktop/projects/blog/posts/wip")
    POSTS_DIR.mkdir(exist_ok=True)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    converted, skipped = [], []

    for src_dir in [src_active, src_wip]:
        for nb_file in sorted(src_dir.glob("*.ipynb")):
            if nb_file.name not in NOTEBOOK_META:
                skipped.append(nb_file.name)
                continue
            slug, title, date, tags, desc = NOTEBOOK_META[nb_file.name]
            fname = convert_notebook(nb_file, slug, title, date, tags, desc)
            converted.append(fname)

        for md_file in sorted(src_dir.glob("*.markdown")):
            if md_file.name in MARKDOWN_META:
                date, slug, tags = MARKDOWN_META[md_file.name]
                fname = convert_markdown(md_file, date, slug, tags)
                converted.append(fname)

    print(f"Converted {len(converted)} posts:")
    for f in converted:
        print(f"  {f}")
    if skipped:
        print(f"\nSkipped (no metadata): {', '.join(skipped)}")
