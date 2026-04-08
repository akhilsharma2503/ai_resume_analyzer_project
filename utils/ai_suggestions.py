def generate_suggestions(text):

    text = text.lower()

    suggestions = []

    # Skill-related suggestions
    if "python" not in text:
        suggestions.append("Consider adding Python skills.")

    if "project" not in text:
        suggestions.append("Add project details section.")

    if "internship" not in text:
        suggestions.append("Include internship experience.")

    if "certification" not in text:
        suggestions.append("Add certifications.")

    if "github" not in text:
        suggestions.append("Include GitHub profile link.")

    if "linkedin" not in text:
        suggestions.append("Add LinkedIn profile link.")

    # Formatting suggestions
    suggestions.append("Use bullet points for readability.")
    suggestions.append("Keep resume length within 1–2 pages.")
    suggestions.append("Highlight key achievements.")

    return "\n".join(suggestions)