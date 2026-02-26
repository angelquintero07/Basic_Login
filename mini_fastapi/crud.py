from sqlalchemy.orm import Session
from models import Usuario
from schemas import UsuarioCreate
from security import hash_password, verify_password

def crear_usuario(db: Session, usuario: UsuarioCreate):
    nuevo = Usuario(
        nombre=usuario.nombre,
        correo=usuario.correo,
        password=hash_password(usuario.password)
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def autenticar_usuario(db: Session, correo: str, password: str):
    usuario = db.query(Usuario).filter(Usuario.correo == correo).first()
    if not usuario:
        return None
    if not verify_password(password, usuario.password):
        return None
    return usuario

def listar_usuarios(db: Session):
    return db.query(Usuario).all()

def actualizar_usuario(db: Session, usuario_id: int, datos: UsuarioCreate):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        return None

    usuario.nombre = datos.nombre
    usuario.correo = datos.correo
    db.commit()
    db.refresh(usuario)
    return usuario

def eliminar_usuario(db: Session, usuario_id: int):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        return None

    db.delete(usuario)
    db.commit()
    return {"mensaje": "Usuario eliminado"}
