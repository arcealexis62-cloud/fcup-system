from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

app = FastAPI(title="Fomuleros Cup API")

from routers import router as api_router
app.include_router(api_router, prefix="/api")

class LoginRequest(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: str
    fullName: str
    email: str
    phone: str
    userType: str # Administrador, Operador, Piloto
    password: str
    status: str # Activo, Inactivo

# Mock Database
users_db = [
    {"id": "admin", "fullName": "Admin User", "email": "admin@fcup.com", "phone": "0981123456", "userType": "Administrador", "password": "password", "status": "Activo"}
]

# Path to static files
STATIC_DIR = os.path.join(os.getcwd(), "static")

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Fomuleros Cup System is running"}

@app.post("/login")
async def login(data: LoginRequest):
    # Search for user by id (username) or email
    user = next((u for u in users_db if (u["id"] == data.username or u["email"] == data.username) and u["password"] == data.password), None)
    
    if user:
        return {"status": "success", "message": "Login successful", "token": "mock-jwt-token", "user": user}
    raise HTTPException(status_code=401, detail="Credenciales inválidas")

@app.get("/users")
async def get_users():
    return users_db

@app.post("/users")
async def create_user(user: User):
    users_db.append(user.dict())
    return {"status": "success", "message": "Usuario creado"}

@app.put("/users/{user_id}")
async def update_user(user_id: str, user: User):
    for i, u in enumerate(users_db):
        if u["id"] == user_id:
            users_db[i] = user.dict()
            return {"status": "success", "message": "Usuario actualizado"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.delete("/users/{user_id}")
async def delete_user(user_id: str):
    global users_db
    users_db = [u for u in users_db if u["id"] != user_id]
    return {"status": "success", "message": "Usuario eliminado"}

# Serve static files
if os.path.exists(STATIC_DIR):
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/")
async def read_index():
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Welcome to Fomuleros Cup System. Frontend not found yet."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
