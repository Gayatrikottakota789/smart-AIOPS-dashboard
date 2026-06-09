import pandas as pd
import io


def parse_file(file_bytes: bytes, filename: str) -> pd.DataFrame | str:
    """
    Parse uploaded file (CSV, Excel, TXT, LOG) into usable format.
    - CSV/Excel → returns Pandas DataFrame
    - TXT/LOG   → returns plain text string
    """
    ext = filename.lower().split(".")[-1]

    if ext == "csv":
        return pd.read_csv(io.BytesIO(file_bytes))

    elif ext in ["xlsx", "xls"]:
        return pd.read_excel(io.BytesIO(file_bytes))

    elif ext in ["txt", "log"]:
        return file_bytes.decode("utf-8", errors="ignore")

    else:
        # Try reading as plain text for unknown formats
        return file_bytes.decode("utf-8", errors="ignore")


def parse_to_text(file_bytes: bytes, filename: str) -> str:
    """
    Always return file content as plain text string.
    Used by Log Analyser to send content to Groq AI.
    """
    ext = filename.lower().split(".")[-1]

    if ext == "csv":
        df = pd.read_csv(io.BytesIO(file_bytes))
        return df.to_string(index=False)

    elif ext in ["xlsx", "xls"]:
        df = pd.read_excel(io.BytesIO(file_bytes))
        return df.to_string(index=False)

    elif ext in ["txt", "log"]:
        return file_bytes.decode("utf-8", errors="ignore")

    else:
        return file_bytes.decode("utf-8", errors="ignore")


def parse_to_dataframe(file_bytes: bytes, filename: str) -> pd.DataFrame:
    """
    Always return file content as Pandas DataFrame.
    Used by Reconciliation service.
    """
    ext = filename.lower().split(".")[-1]

    if ext == "csv":
        return pd.read_csv(io.BytesIO(file_bytes))

    elif ext in ["xlsx", "xls"]:
        return pd.read_excel(io.BytesIO(file_bytes))

    else:
        raise ValueError(f"Unsupported file format: {ext}. Please upload CSV or Excel.")
