from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/files")
def read_files():
    return os.listdir("./files")

@app.post("/files")
def create_file(file_data: dict):
    with open(f"./files/{file_data['filename']}", "w") as f:
        f.write(file_data["content"])
    return {"message": "File created: " + file_data["filename"] + " with content: " + file_data["content"]}

@app.get("/files/{file_name}")
def read_file(file_name: str):
    try:
        with open(f"./files/{file_name}", "r") as f:
            content = f.read()
        return {"filename": file_name, "content": content}
    except FileNotFoundError:
        return {"error": "File not found"}, 404
    
