
from fastapi import FastAPI, HTTPException
from typing import Any
import pandas as pd

app = FastAPI(title="Invoice Spend Summary API")


@app.post("/analyze")
async def analyze_invoice_data(data: list[dict[str, Any]]):

    try:
        # 1. Convert incoming JSON into DataFrame
        df = pd.DataFrame(data)

        if df.empty:
            raise HTTPException(status_code=400, detail="Empty invoice data")

        # 2. Columns to analyze
        columns = [
            "currency",
            "uom",
            "item_description",
            "vendor_name"
        ]

        # 3. Validate columns
        missing_columns = [col for col in columns if col not in df.columns]

        if missing_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Missing columns: {missing_columns}"
            )

        # 4. Generate value counts
        result = {}

        for col in columns:

            counts = df[col].dropna().value_counts()

            result[col] = {
                str(key): int(value)
                for key, value in counts.items()
            }

        # 5. Return JSON response
        return {
            "status": "success",
            "total_records": len(df),
            "summary": result
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def home():
    return {"message": "Invoice Spend Summary API is running"}
