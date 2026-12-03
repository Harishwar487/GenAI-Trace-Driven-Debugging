
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from langsmith import traceable


# Load project environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Trace the tool execution in LangSmith
@traceable(name="Refund Eligibility Tool")
def check_refund_eligibility(purchase_date):

    try:
        purchase_date = datetime.strptime(
            purchase_date,
            "%Y-%m-%d"
        )

    except ValueError:
        return {
            "success": False,
            "error": "Invalid date format. Expected YYYY-MM-DD."
        }

    today = datetime.now()
    days_since_purchase = (today - purchase_date).days

    if days_since_purchase < 0:
        return {
            "success": False,
            "error": "Purchase date cannot be in the future."
        }

    if days_since_purchase <= 30:
        return {
            "success": True,
            "eligible": True,
            "message": "Customer is eligible for a refund."
        }

    return {
        "success": True,
        "eligible": False,
        "message": "Refund period has expired."
    }


if __name__ == "__main__":

    result = check_refund_eligibility("2026-11-20")

    print("TOOL RESULT:")
    print(result)
