import csv
import io
import uvicorn
from fastapi import FastAPI, UploadFile

from models.manager import Manager

app = FastAPI()

base_manager = Manager(2)

@app.post("/assignWithCsv")
def upload_csv(file: UploadFile):
    if file.content_type != "text/csv":
         return {"error": "File must be a CSV"}
    content = file.file.read().decode("utf-8")
    reader = csv.reader(io.StringIO(content))
    next(reader)
    rows = list(reader)
    base_manager.add_soldier(rows)

    return {
        "message": f"Successfully processed CSV with {len(rows)} rows"
    }




if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)