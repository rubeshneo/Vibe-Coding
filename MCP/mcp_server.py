from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith.",
    "report.pdf": "The report details the condenser tower.",
    "financials.docx": "Project budget and expenditures.",
    "plan.md": "Project implementation steps."
}

# ---------------- TOOLS ----------------

@mcp.tool(
    name="read_doc_contents",
    description="Read document contents"
)
def read_document(
    doc_id: str = Field(description="Document ID")
):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} not found")

    return docs[doc_id]


@mcp.tool(
    name="edit_document",
    description="Edit document contents"
)
def edit_document(
    doc_id: str = Field(description="Document ID"),
    old_str: str = Field(description="Text to replace"),
    new_str: str = Field(description="New text")
):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)

    return docs[doc_id]

# ---------------- RESOURCES ----------------

@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs():
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    if doc_id not in docs:
        raise ValueError(f"{doc_id} not found")

    return docs[doc_id]

# ---------------- PROMPTS ----------------

@mcp.prompt(
    name="format",
    description="Format document into markdown"
)
def format_document(
    doc_id: str = Field(description="Document ID")
):
    prompt = f"""
Reformat this document into markdown.

Document ID:
{doc_id}

Use headers, bullet points, tables etc.
"""

    return prompt

if __name__ == "__main__":
    mcp.run()