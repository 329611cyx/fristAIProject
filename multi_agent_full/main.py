from fastapi import FastAPI
from pydantic import BaseModel
import subprocess, sys

app = FastAPI()

def run_code(code):
    try:
        with open("temp.py","w") as f:
            f.write(code)
        out = subprocess.check_output([sys.executable,"temp.py"],stderr=subprocess.STDOUT,timeout=5)
        return out.decode()
    except Exception as e:
        return str(e)

class Req(BaseModel):
    task: str

@app.post("/run")
def run(req: Req):
    task = req.task
    plan = f"Plan for: {task}"
    codeA = f"print('Hello from A: {task}')"
    codeB = f"print('Hello from B: {task}')"
    review = "A is better"
    result = run_code(codeA)

    return {
        "plan": plan,
        "code_A": codeA,
        "code_B": codeB,
        "review": review,
        "execution": result
    }
