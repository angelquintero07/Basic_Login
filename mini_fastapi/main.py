from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from database import SessionLocal, engine
from security import create_access_token
from dependencies import get_current_user

import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- DB ----------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- AUTH ----------
@app.post("/register", status_code=201)
def register(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return crud.crear_usuario(db, usuario)


@app.post("/login", response_model=schemas.Token)
def login(datos: schemas.UsuarioLogin, db: Session = Depends(get_db)):
    usuario = crud.autenticar_usuario(
        db,
        datos.correo,
        datos.password
    )

    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos"
        )

    access_token = create_access_token(
        data={"sub": usuario.correo}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

# ---------- RUTAS PROTEGIDAS ----------
@app.get("/usuarios")
def listar_usuarios(
    db: Session = Depends(get_db),
    usuario_actual: str = Depends(get_current_user)
):
    return crud.listar_usuarios(db)


@app.put("/usuarios/{usuario_id}")
def actualizar_usuario(
    usuario_id: int,
    usuario: schemas.UsuarioCreate,
    db: Session = Depends(get_db),
    usuario_actual: str = Depends(get_current_user)
):
    resultado = crud.actualizar_usuario(db, usuario_id, usuario)
    if not resultado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return resultado


@app.delete("/usuarios/{usuario_id}")
def eliminar_usuario(
    usuario_id: int,
    db: Session = Depends(get_db),
    usuario_actual: str = Depends(get_current_user)
):
    resultado = crud.eliminar_usuario(db, usuario_id)
    if not resultado:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return resultado
