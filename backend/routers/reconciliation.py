from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
from backend.services.recon_service import reconcile
from backend.utils.pdf_exporter import generate_recon_pdf
import pandas as pd
import io

router = APIRouter()


@router.post("/reconcile")
async def reconcile_endpoint(
    orders_file: UploadFile = File(...),
    payments_file: UploadFile = File(...)
):
    """
    Receive orders + payments files, reconcile them, return mismatch summary.
    """
    try:
        orders_bytes   = await orders_file.read()
        payments_bytes = await payments_file.read()
        result = reconcile(
            orders_bytes,   orders_file.filename,
            payments_bytes, payments_file.filename
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Reconciliation failed: {str(e)}")


@router.post("/export-recon-pdf")
async def export_recon_pdf(
    orders_file: UploadFile = File(...),
    payments_file: UploadFile = File(...)
):
    """
    Reconcile and return a downloadable PDF report.
    """
    try:
        orders_bytes   = await orders_file.read()
        payments_bytes = await payments_file.read()
        result = reconcile(
            orders_bytes,   orders_file.filename,
            payments_bytes, payments_file.filename
        )
        pdf_bytes = generate_recon_pdf(result)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": "attachment; filename=reconciliation_report.pdf"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF export failed: {str(e)}")


@router.post("/export-recon-excel")
async def export_recon_excel(
    orders_file: UploadFile = File(...),
    payments_file: UploadFile = File(...)
):
    """
    Reconcile and return a downloadable Excel report.
    """
    try:
        orders_bytes   = await orders_file.read()
        payments_bytes = await payments_file.read()
        result = reconcile(
            orders_bytes,   orders_file.filename,
            payments_bytes, payments_file.filename
        )
        mismatch_df = pd.DataFrame(result.get("mismatch_list", []))
        summary_df = pd.DataFrame([{
            "Total Orders":  result["total_orders"],
            "Matched":       result["matched"],
            "Mismatched":    result["mismatched"],
            "Unmatched":     result["unmatched"],
            "Match Rate %":  result["match_rate"],
            "Total Gap INR": result["total_gap_inr"]
        }])
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            summary_df.to_excel(writer, sheet_name="Summary", index=False)
            mismatch_df.to_excel(writer, sheet_name="Mismatches", index=False)
        output.seek(0)
        return Response(
            content=output.read(),
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": "attachment; filename=reconciliation_report.xlsx"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Excel export failed: {str(e)}")
