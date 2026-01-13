import os
from datetime import date
from sqlalchemy import (
    create_engine, Column, Integer, String, ForeignKey, Date, Enum
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "VotreMdp")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "universite_dev")  # changé

DB_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

db_engine = create_engine(DB_URL, pool_pre_ping=True)  # changé (engine -> db_engine)
SessionLocal = sessionmaker(bind=db_engine, autoflush=False, autocommit=False)  # changé
Base = declarative_base()


class Etudiant(Base):
    __tablename__ = "ETUDIANT"

    id_etudiant = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=True)
    date_naissance = Column(Date, nullable=True)

    inscriptions = relationship("Inscription", back_populates="etudiant", cascade="all, delete-orphan")


class Cours(Base):
    __tablename__ = "COURS"

    id_cours = Column(Integer, primary_key=True, autoincrement=True)
    code_cours = Column(String(20), unique=True, nullable=False)
    libelle = Column(String(150), nullable=False)
    credits = Column(Integer, nullable=False, default=3)

    inscriptions = relationship("Inscription", back_populates="cours", cascade="all, delete-orphan")


class Inscription(Base):
    __tablename__ = "INSCRIPTION"

    id_inscription = Column(Integer, primary_key=True, autoincrement=True)
    id_etudiant = Column(Integer, ForeignKey("ETUDIANT.id_etudiant"), nullable=False)
    id_cours = Column(Integer, ForeignKey("COURS.id_cours"), nullable=False)
    date_inscription = Column(Date, nullable=False)
    statut = Column(Enum("ACTIVE", "ANNULEE"), default="ACTIVE")

    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")


def init_db():
    """Create tables if they don't exist."""
    Base.metadata.create_all(db_engine)


if __name__ == "__main__":
    init_db()
    print("Tables created/verified.")


like the oneces before