from fastapi import FastAPI, UploadFile, File
from markitdown import MarkItDown
import tempfile, os

app = FastAPI()
md = MarkItDown()

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/convert")
async def convert(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name
    result = md.convert(tmp_path)
    os.unlink(tmp_path)
    return {"markdown": result.text_content}