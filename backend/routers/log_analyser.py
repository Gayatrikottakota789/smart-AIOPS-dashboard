from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
from backend.services.log_service import analyse_log
from backend.utils.pdf_exporter import generate_log_pdf

router = APIRouter()


@router.post("/analyse-log")
async def analyse_log_endpoint(file: UploadFile = File(...)):
    """
    Receive a log file, analyse it using Groq AI, return structured results.
    """
    try:
        file_bytes = await file.read()
        result = analyse_log(file_bytes, file.filename)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Log analysis failed: {str(e)}")


@router.post("/export-log-pdf")
async def export_log_pdf(file: UploadFile = File(...)):
    """
    Analyse log file and return a downloadable PDF report.
    """
    try:
        file_bytes = await file.read()
        result = analyse_log(file_bytes, file.filename)
        pdf_bytes = generate_log_pdf(result)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=log_analysis_report.pdf"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF export failed: {str(e)}")
