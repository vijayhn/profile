import requests
import json
from urllib.parse import urlparse, parse_qs, unquote


from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs
from ollama import chat

research_notes = []
MODEL = "qwen3.5:2b"


def search_web(query, max_results):
    max_results = int(max_results)
    response = requests.post(
        "https://api.tavily.com/search",
        headers={
            "Authorization": "Bearer tvly-3FMlnz-MEaFvJ27OFq6ZRm56ctAZ6TtNIRYIjuvx4BWDoLd9T",  # Key goes here
            "Content-Type": "application/json",
        },
        json={
            "query": query,
            "max_results": max_results,
        },
        timeout=20,
    )

    response.raise_for_status()

    data = response.json()

    results = [
            {
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "snippet": item.get("content", ""),  # Mapped to "snippet"
            }
            for item in data.get("results", [])
        ]

    return results


def read_webpage(url):
    """
    Download a webpage and extract its text.

    Args:
        url: Webpage URL.

    Returns:
        Extracted webpage text or an error message.
    """

    if url.startswith("//"):
        url = "https:" + url

    # Extract the real URL from
    # DuckDuckGo redirect URL
    parsed_url = urlparse(url)

    if "duckduckgo.com" in parsed_url.netloc:
        params = parse_qs(parsed_url.query)

        if "uddg" in params:
            url = params["uddg"][0]

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=20
        )

        response.raise_for_status()

    except requests.exceptions.RequestException as e:

        return {
            "status": "error",
            "url": url,
            "error": str(e)
        }

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    for element in soup(
        ["script", "style", "noscript"]
    ):
        element.decompose()

    text = soup.get_text(
        "\n",
        strip=True
    )

    return text[:12000]


def add_research_note(
    source,
    finding,
    evidence
):
    """
    Store an important research finding.
IMPORTANT:
    This tool accepts exactly three arguments:

    source:
        The URL or name of the source.

    finding:
        The specific claim or conclusion
        extracted from the source.

    evidence:
        The text or information from the source
        that supports the finding.

    Do not use title or summary.
    
    Returns:
        Confirmation message.
    """

    research_notes.append({
        "source": source,
        "finding": finding,
        "evidence": evidence,
        "verified": False
    })

    return {
        "status": "stored",
        "finding": finding
    }


def get_research_notes():
    """
    Return all research notes collected so far.
    """

    return [
        note.copy()
        for note in research_notes
    ]



def mark_note_verified(
    source,
    finding
):
    """
    Mark a matching research note as verified.
    """

    for note in research_notes:

        if (
            note["source"] == source
            and note["finding"] == finding
        ):
            note["verified"] = True

            return {
                "status": "verified",
                "finding": finding
            }

    return {
        "status": "not_found",
        "finding": finding
    }

def verify_finding(
    source,
    finding,
    evidence
):
    """
    Check whether evidence supports a finding.
    """

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an evidence verification assistant. "
                    "Determine whether the supplied evidence "
                    "supports the supplied finding. "
                    "Return JSON with exactly two fields: "
                    "supported and explanation. "
                    "supported must be true or false."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Source:\n{source}\n\n"
                    f"Finding:\n{finding}\n\n"
                    f"Evidence:\n{evidence}"
                )
            }
        ],
        format="json"
    )

    result = json.loads(
        response.message.content
    )

    if result["supported"]:

        mark_note_verified(
            source,
            finding
        )

    return result

def get_verified_research_notes():
    """
    Return only verified research notes.
    """

    return [
        note.copy()
        for note in research_notes
        if note.get("verified", False)
    ]
