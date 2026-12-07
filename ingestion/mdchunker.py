import re

def chunk_md(file_path):
    content = file_path.read_text(encoding="utf-8")

    exhibit = file_path.stem
    section = None
    subsection = None

    chunks = []
    current_text = []

    def save_chunk():
        nonlocal current_text

        text = "\n".join(current_text).strip()

        if text:
            chunks.append({
                "exhibit": exhibit,
                "section": section or "",
                "subsection": subsection or "",
                "content": (
                    f"{subsection}\n\n{text}" if subsection
                    else f"{section}\n\n{text}"
                )
            })

        current_text = []

    for line in content.splitlines():

        if re.match(r"^###\s+", line):
            save_chunk()
            subsection = line[4:].strip()

        elif re.match(r"^##\s+", line):
            save_chunk()
            section = line[3:].strip()
            subsection = None

        elif re.match(r"^#\s+", line):
            save_chunk()
            exhibit = line[2:].strip()
            section = None
            subsection = None

        elif not line.strip():
            save_chunk()

        else:
            current_text.append(line)

    save_chunk()

    return chunks
