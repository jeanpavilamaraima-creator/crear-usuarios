from fastapi import FastAPI, Depends, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import crud
from archivos import schemas
from archivos.databases import get_db

app = FastAPI()

# Configuración de plantillas (debe apuntar a tu carpeta 'templates')
templates = Jinja2Templates(directory="templates")

# Ruta Principal (GET /): Muestra el formulario
@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Ruta de Registro (POST /register): Procesa el formulario HTML
@app.post("/register", response_class=HTMLResponse)
def register_user(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    # Verificar si existe
    existing_user = crud.get_user_by_username(db, username=username)
    if existing_user:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": f"El usuario '{username}' ya existe."
        })
    
    # Crear usuario
    user_schema = schemas.UserCreate(username=username, password=password)
    crud.create_user(db=db, user=user_schema)
    
    return templates.TemplateResponse("index.html", {
        "request": request,
        "success": f"Usuario '{username}' creado exitosamente. Ahora puedes hacer login."
    })

# Ruta de Login (POST /login): Procesa el formulario HTML
@app.post("/login", response_class=HTMLResponse)
def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = crud.authenticate_user(db, username, password)
    if not user:
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": "Usuario o contraseña incorrectos."
        })
    
    return templates.TemplateResponse("index.html", {
        "request": request,
        "success": f"¡Bienvenido, {user.username}! Login exitoso."
    })


