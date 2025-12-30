import json
from sqlalchemy.orm import Session
from databases import SessionLocal, engine, Base 
from schemas import UserCreate
import crud

# Crea las tablas si no existen (por si acaso)
Base.metadata.create_all(bind=engine)

def seed_users():
    db: Session = SessionLocal()
    try:
        with open('users_seed.json', 'r') as file:
            users_data = json.load(file)
        
        for user_data in users_data:
            user = UserCreate(username=user_data['username'], password=user_data['password'])
            existing_user = crud.get_user_by_username(db, username=user.username)
            if existing_user:
                print(f"Usuario {user.username} ya existe. Saltando.")
                continue
            created_user = crud.create_user(db=db, user=user)
            print(f"Usuario {created_user.username} creado exitosamente.")
    finally:
        db.close()

if __name__ == "__main__":
    seed_users()