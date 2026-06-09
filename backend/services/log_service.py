import os
from groq import Groq
from backend.utils.file_parser import parse_to_text


# Initialize Groq client using API key from .env
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def analyse_log(file_bytes: bytes, filename: str) -> dict:
    """
    Analyse a log file using Groq AI (LLaMA 3).
    Returns structured analysis: summary, error count, severity, root cause, suggestions.
    """

    # Step 1: Convert file to plain text
    log_text = parse_to_text(file_bytes, filename)

    # Limit to 4000 characters to stay within token limits
    log_text_trimmed = log_text[:4000]

    # Step 2: Build the AI prompt
    prompt = f"""
You are an expert log file analyser. Analyse the following log file content and provide a structured analysis.

LOG FILE NAME: {filename}
LOG CONTENT:
{log_text_trimmed}

Please provide your analysis in the following format EXACTLY:

SUMMARY: [One sentence overview of what the log shows]
ERROR_COUNT: [Total number of errors found as a number]
WARNING_COUNT: [Total number of warnings found as a number]
SEVERITY: [Overall severity - choose one: LOW, MEDIUM, HIGH, CRITICAL]
ROOT_CAUSE: [Main root cause of the issues found]
SUGGESTIONS: [2-3 specific fix suggestions separated by semicolons]
TOP_ERRORS: [Top 3 error messages separated by semicolons]
"""

    # Step 3: Call Groq API
    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {
                "role": "system",
                "content": "You are an expert system administrator and log file analyser. Always respond in the exact format requested."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1024
    )

    # Step 4: Extract the AI response text
    ai_response = response.choices[0].message.content

    # Step 5: Parse the structured response into a dictionary
    result = parse_ai_response(ai_response, filename, log_text)

    return result


def parse_ai_response(ai_text: str, filename: str, original_text: str) -> dict:
    """
    Parse the structured AI response text into a clean dictionary.
    """
    lines = ai_text.strip().split("\n")
    data = {}

    for line in lines:
        if ":" in line:
            key, _, value = line.partition(":")
            data[key.strip()] = value.strip()

    # Build clean result with fallbacks
    return {
        "filename": filename,
        "summary":      data.get("SUMMARY", "Analysis complete."),
        "error_count":  safe_int(data.get("ERROR_COUNT", "0")),
        "warning_count":safe_int(data.get("WARNING_COUNT", "0")),
        "severity":     data.get("SEVERITY", "LOW"),
        "root_cause":   data.get("ROOT_CAUSE", "No critical issues found."),
        "suggestions":  data.get("SUGGESTIONS", "No action needed.").split(";"),
        "top_errors":   data.get("TOP_ERRORS", "None").split(";"),
        "raw_log_preview": original_text[:500]
    }


def safe_int(value: str) -> int:
    """Safely convert string to int, return 0 if it fails."""
    try:
        return int("".join(filter(str.isdigit, value)))
    except:
        return 0
