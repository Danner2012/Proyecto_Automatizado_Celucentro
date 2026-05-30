from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import os

app = FastAPI(title="QA Orchestrator API")

# Habilitar CORS para el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "QA Orchestrator API is running"}

@app.get("/tests")
def list_tests():
    """Lista los archivos de prueba disponibles."""
    # Obtener la ruta absoluta de la carpeta de tests relativa a este script
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tests_path = os.path.join(base_dir, "selenium_core", "tests")
    
    try:
        if not os.path.exists(tests_path):
            return {"tests": [], "error": f"Path not found: {tests_path}"}
        files = [f for f in os.listdir(tests_path) if f.startswith("test_") and f.endswith(".py")]
        return {"tests": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/run-test/{test_name}")
def run_test(test_name: str):
    """Ejecuta un test específico y devuelve el resultado."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    test_file = os.path.join(base_dir, "selenium_core", "tests", test_name)
    
    if not os.path.exists(test_file):
        raise HTTPException(status_code=404, detail=f"Test file not found at: {test_file}")

    try:
        # Ejecutar pytest usando la ruta absoluta
        result = subprocess.run(
            ["pytest", test_file, "-v"],
            capture_output=True,
            text=True,
            cwd=base_dir # Ejecutar desde la raíz del proyecto QA
        )
        
        return {
            "status": "success" if result.returncode == 0 else "failed",
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
