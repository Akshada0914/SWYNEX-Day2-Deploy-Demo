
from flask import Flask, render_template
from pathlib import Path
import csv
import math

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "output" / "working-data.csv"

REQUIRED_FIELDS = {
    "component",
    "environment",
    "requests",
    "storage_gb",
    "unit_cost"
}


def load_data():
    records = []

    if not DATA_FILE.exists():
        raise ValueError("Input file is missing.")

    with DATA_FILE.open("r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("Input file is empty.")

        if not REQUIRED_FIELDS.issubset(reader.fieldnames):
            raise ValueError("Required fields are missing.")

        for line, row in enumerate(reader, start=2):

            for field in REQUIRED_FIELDS:
                if row.get(field) is None or not row[field].strip():
                    raise ValueError(
                        f"Row {line}: Missing value for {field}."
                    )

            component = row["component"].strip()
            environment = row["environment"].strip()

            if component not in ["compute", "storage", "network"]:
                raise ValueError(
                    f"Row {line}: Invalid component."
                )

            if environment not in ["local", "preview"]:
                raise ValueError(
                    f"Row {line}: Invalid environment."
                )

            try:
                requests = int(row["requests"])
                storage = float(row["storage_gb"])
                cost = float(row["unit_cost"])
            except ValueError:
                raise ValueError(
                    f"Row {line}: Invalid numeric value."
                )

            if not math.isfinite(storage) or not math.isfinite(cost):
                raise ValueError(
                    f"Row {line}: Numeric values must be finite."
                )

            if requests < 0 or storage < 0 or cost < 0:
                raise ValueError(
                    f"Row {line}: Negative values are not allowed."
                )

            records.append({
                "component": component,
                "environment": environment,
                "requests": requests,
                "storage_gb": storage,
                "unit_cost": cost
            })

    if not records:
        raise ValueError("Dataset contains no records.")

    return records


@app.route("/")
def dashboard():
    try:
        records = load_data()

        return render_template(
            "index.html",
            records=records,
            total_records=len(records),
            total_requests=sum(r["requests"] for r in records),
            total_storage=sum(r["storage_gb"] for r in records)
        )

    except ValueError as error:
        return render_template(
            "error.html",
            error=str(error)
        ), 400

    except OSError:
        return render_template(
            "error.html",
            error="Unable to read the input file."
        ), 500


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
