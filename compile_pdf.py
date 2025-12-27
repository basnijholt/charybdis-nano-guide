#!/usr/bin/env python3
"""
Compile BastardKB Charybdis Nano documentation to PDF.

This script:
1. Collects all markdown files in order (by nav_order)
2. Resolves Jekyll includes
3. Embeds images as base64
4. Removes Jekyll front matter and special syntax
5. Creates a self-contained HTML file that can be printed to PDF
"""

import base64
import mimetypes
import re
from pathlib import Path

import markdown2


# Directories
REPO_DIR = Path("docs-repo")
DOCS_DIR = REPO_DIR / "bg_cnano"
INCLUDES_DIR = REPO_DIR / "_includes"
ASSETS_DIR = REPO_DIR / "assets"
OUTPUT_DIR = Path("output")


def extract_front_matter(content: str) -> tuple[dict, str]:
    """Extract YAML front matter from markdown content."""
    if content.startswith("---"):
        parts = content.split("---", 2)
        if len(parts) >= 3:
            front_matter = {}
            for line in parts[1].strip().split("\n"):
                if ":" in line:
                    key, value = line.split(":", 1)
                    front_matter[key.strip()] = value.strip()
            return front_matter, parts[2]
    return {}, content


def resolve_includes(content: str) -> str:
    """Resolve Jekyll include directives."""
    include_pattern = r"\{%\s*include\s+(\S+)\s*%\}"

    def replace_include(match):
        include_file = match.group(1)
        include_path = INCLUDES_DIR / include_file
        if include_path.exists():
            included_content = include_path.read_text()
            # Recursively resolve includes
            return resolve_includes(included_content)
        return f"[Include not found: {include_file}]"

    return re.sub(include_pattern, replace_include, content)


def embed_image_as_base64(img_path: Path) -> str | None:
    """Convert image to base64 data URI."""
    if not img_path.exists():
        return None

    mime_type, _ = mimetypes.guess_type(str(img_path))
    if mime_type is None:
        mime_type = "image/jpeg"

    with open(img_path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")

    return f"data:{mime_type};base64,{data}"


def fix_image_paths(content: str, base_path: Path, embed: bool = True) -> str:
    """Fix image paths and optionally embed as base64."""
    def replace_image(match):
        alt_text = match.group(1)
        img_path = match.group(2)

        # Handle relative paths
        if img_path.startswith("../"):
            # Resolve relative to repo root
            resolved = (DOCS_DIR / img_path).resolve()
        elif img_path.startswith("/"):
            resolved = REPO_DIR / img_path.lstrip("/")
        else:
            resolved = base_path / img_path

        if embed and resolved.exists():
            data_uri = embed_image_as_base64(resolved)
            if data_uri:
                return f"![{alt_text}]({data_uri})"

        # Fallback to file:// URL for local images
        if resolved.exists():
            return f"![{alt_text}](file://{resolved})"
        return match.group(0)

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", replace_image, content)


def clean_jekyll_syntax(content: str) -> str:
    """Remove Jekyll-specific syntax."""
    # Remove TOC markers
    content = re.sub(r"1\.\s*TOC\s*\{:toc\}", "", content)

    # Convert Jekyll callouts to styled divs
    content = re.sub(r"\{:\s*\.tip\s*\}", "\n> **Tip:**", content)
    content = re.sub(r"\{:\s*\.warning\s*\}", "\n> **Warning:**", content)
    content = re.sub(r"\{:\s*\.note\s*\}", "\n> **Note:**", content)

    # Remove other Jekyll attributes
    content = re.sub(r"\{:[^}]+\}", "", content)

    # Remove youtube includes (they won't work in PDF)
    content = re.sub(r"\{%\s*include\s+youtube\.html[^%]*%\}", "[Video - see online version]", content)

    # Fix Jekyll links
    content = re.sub(r"\{\{site\.baseurl\}\}", "https://docs.bastardkb.com", content)

    return content


def get_ordered_files() -> list[tuple[int, Path]]:
    """Get markdown files ordered by nav_order, then by filename for duplicates."""
    files = []
    for md_file in DOCS_DIR.glob("*.md"):
        content = md_file.read_text()
        front_matter, _ = extract_front_matter(content)
        nav_order = int(front_matter.get("nav_order", 100))
        # Skip the index page (it's just a container/parent page)
        if md_file.name == "01index.md":
            continue
        files.append((nav_order, md_file.name, md_file))

    # Sort by nav_order first, then by filename for stable ordering
    return [(nav, path) for nav, name, path in sorted(files, key=lambda x: (x[0], x[1]))]


def compile_markdown(language: str = "en", embed_images: bool = True) -> str:
    """Compile all markdown files into a single document."""
    ordered_files = get_ordered_files()

    combined_content = []
    combined_content.append("# Charybdis Nano Build Guide\n\n")
    combined_content.append("*Bastard Keyboards*\n\n")
    combined_content.append("---\n\n")

    for nav_order, md_file in ordered_files:
        print(f"Processing: {md_file.name}")
        content = md_file.read_text()
        front_matter, body = extract_front_matter(content)

        # Get title
        title = front_matter.get("title", md_file.stem)

        # Skip if this is just an index page with no content
        if body.strip() in ["1. TOC\n{:toc}", ""]:
            continue

        # Resolve includes
        body = resolve_includes(body)

        # Fix image paths
        body = fix_image_paths(body, md_file.parent, embed=embed_images)

        # Clean Jekyll syntax
        body = clean_jekyll_syntax(body)

        # Add section header if not present
        if not body.strip().startswith("#"):
            combined_content.append(f"# {title}\n\n")

        combined_content.append(body)
        combined_content.append("\n\n---\n\n")

    return "".join(combined_content)


def markdown_to_html(markdown_content: str) -> str:
    """Convert markdown to HTML."""
    html = markdown2.markdown(
        markdown_content,
        extras=[
            "fenced-code-blocks",
            "tables",
            "header-ids",
            "strike",
            "task_list",
        ]
    )
    return html


def create_html(html_content: str, output_file: Path, title: str):
    """Create standalone HTML file with embedded CSS for printing."""
    # CSS for nice print styling
    css = """
        @page {
            size: A4;
            margin: 2cm;
        }

        @media print {
            body {
                font-size: 10pt;
            }
            h1 {
                page-break-before: always;
            }
            h1:first-of-type {
                page-break-before: avoid;
            }
            h2, h3 {
                page-break-after: avoid;
            }
            img {
                page-break-inside: avoid;
                max-height: 400px;
            }
            .no-print {
                display: none;
            }
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 2em;
        }

        h1 {
            color: #1a1a1a;
            border-bottom: 2px solid #333;
            padding-bottom: 0.3em;
            font-size: 24pt;
            margin-top: 1.5em;
        }

        h2 {
            color: #2c2c2c;
            border-bottom: 1px solid #ddd;
            padding-bottom: 0.2em;
            font-size: 18pt;
            margin-top: 1.5em;
        }

        h3 {
            color: #3c3c3c;
            font-size: 14pt;
            margin-top: 1em;
        }

        img {
            max-width: 100%;
            height: auto;
            display: block;
            margin: 1em auto;
            border: 1px solid #ddd;
            border-radius: 4px;
        }

        blockquote {
            border-left: 4px solid #4a90d9;
            padding-left: 1em;
            margin-left: 0;
            background-color: #f8f9fa;
            padding: 0.5em 1em;
            border-radius: 0 4px 4px 0;
        }

        blockquote strong {
            color: #4a90d9;
        }

        code {
            background-color: #f5f5f5;
            padding: 0.2em 0.4em;
            border-radius: 3px;
            font-size: 90%;
        }

        pre {
            background-color: #f5f5f5;
            padding: 1em;
            border-radius: 4px;
            overflow-x: auto;
        }

        ul, ol {
            padding-left: 2em;
        }

        li {
            margin-bottom: 0.3em;
        }

        hr {
            border: none;
            border-top: 1px solid #ddd;
            margin: 2em 0;
        }

        a {
            color: #4a90d9;
            text-decoration: none;
        }

        table {
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 0.5em;
            text-align: left;
        }

        th {
            background-color: #f5f5f5;
        }

        .print-button {
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 10px 20px;
            background: #4a90d9;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14pt;
        }

        .print-button:hover {
            background: #357abd;
        }
    """

    # Create a complete HTML document
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
{css}
    </style>
</head>
<body>
    <button class="print-button no-print" onclick="window.print()">Print / Save as PDF</button>
    {html_content}
</body>
</html>
"""

    output_file.write_text(full_html)
    print(f"Generated: {output_file}")


def main():
    """Main function to generate HTML files for printing."""
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Generate English HTML
    print("\n=== Generating English HTML ===\n")
    markdown_en = compile_markdown("en")
    html_en = markdown_to_html(markdown_en)
    create_html(html_en, OUTPUT_DIR / "charybdis_nano_build_guide_EN.html", "Charybdis Nano Build Guide")

    # Save intermediate markdown for translation
    (OUTPUT_DIR / "charybdis_nano_build_guide_EN.md").write_text(markdown_en)
    print(f"Saved markdown: {OUTPUT_DIR / 'charybdis_nano_build_guide_EN.md'}")

    print("\n" + "=" * 60)
    print("HTML file generated successfully!")
    print("=" * 60)
    print(f"\nTo create a PDF:")
    print(f"1. Open the HTML file in your browser:")
    print(f"   {(OUTPUT_DIR / 'charybdis_nano_build_guide_EN.html').absolute()}")
    print(f"2. Click the 'Print / Save as PDF' button or press Ctrl+P")
    print(f"3. Select 'Save as PDF' as the destination")
    print("=" * 60)


if __name__ == "__main__":
    main()
