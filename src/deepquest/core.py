import re

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "how", "in", "is", "it", "of", "on", "or", "that", "the", "their",
    "this", "to", "what", "when", "where", "which", "who", "why", "with"
}


def _terms(text):
    return {
        token.casefold()
        for token in re.findall(r"[A-Za-z0-9][A-Za-z0-9_-]*", text)
        if token.casefold() not in STOP_WORDS and len(token) > 2
    }


def validate_request(request):
    errors = []
    if not isinstance(request, dict):
        return ["request must be an object"]
    question = request.get("question")
    if not isinstance(question, str) or not question.strip():
        errors.append("question must be a non-empty string")
    sources = request.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a non-empty list")
        return errors
    seen = set()
    for index, source in enumerate(sources):
        if not isinstance(source, dict):
            errors.append(f"source at index {index} must be an object")
            continue
        source_id = source.get("id")
        notes = source.get("notes")
        if not isinstance(source_id, str) or not source_id.strip():
            errors.append(f"source at index {index} has an invalid id")
        elif source_id in seen:
            errors.append(f"duplicate source id: {source_id}")
        else:
            seen.add(source_id)
        if not isinstance(notes, str) or not notes.strip():
            errors.append(f"source {source_id} must contain non-empty notes")
    return errors


def decompose_question(question):
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question must be a non-empty string")
    topic = question.strip().rstrip(" ?.")
    return [
        f"What key concepts and terms are central to: {topic}?",
        f"What evidence in the supplied sources relates to: {topic}?",
        f"What limitations, disagreements, or missing information affect: {topic}?"
    ]


def organize_evidence(question, sources):
    terms = _terms(question)
    evidence = []
    for source in sources:
        sentences = re.split(r"(?<=[.!?])\s+|\n+", source["notes"].strip())
        for sentence in sentences:
            clean = sentence.strip()
            if clean and terms.intersection(_terms(clean)):
                evidence.append({
                    "source_id": source["id"],
                    "text": clean,
                    "matched_terms": sorted(terms.intersection(_terms(clean)))
                })
    return evidence


def generate_brief(request):
    errors = validate_request(request)
    if errors:
        return {"valid": False, "errors": errors, "brief": None}
    question = request["question"].strip()
    subquestions = decompose_question(question)
    evidence = organize_evidence(question, request["sources"])
    gaps = []
    if not evidence:
        gaps.append("No source-note sentences matched the research question terms.")
    gaps.append("Source authenticity and whether each sentence truly supports a claim require human review.")
    return {
        "valid": True,
        "errors": [],
        "brief": {
            "research_question": question,
            "subquestions": subquestions,
            "candidate_evidence": evidence,
            "candidate_evidence_count": len(evidence),
            "evidence_gaps": gaps,
            "next_steps": [
                "Review each candidate sentence in its original source context.",
                "Record full bibliographic details outside this prototype.",
                "Compare sources and investigate contradictions.",
                "Revise the research question if the supplied evidence is too broad or narrow."
            ],
            "limitations": [
                "Evidence retrieval uses lexical overlap, not semantic entailment.",
                "No external sources are searched or verified.",
                "Candidate sentences are not automatically established findings."
            ]
        }
    }
