import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class DoctorCreate(BaseModel):
    name: str
    crm: str
    state: str
    city: str | None = None
    specialty: str
    verified: bool
    rqe: str | None = None

@app.get("/")
def read_root():
    return {"message": "Backend MedCheck funcionando"}

@app.get("/doctors")
def get_doctors():
    response = supabase.table("doctors").select("*").execute()
    return response.data

@app.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: str):
    response = (
        supabase
        .table("doctors")
        .select("*")
        .eq("id", doctor_id)
        .execute()
    )

    if len(response.data) == 0:
        return {"error": "Médico não encontrado"}

    return response.data[0]

@app.post("/doctors")
def create_doctor(doctor: DoctorCreate):
    response = (
        supabase
        .table("doctors")
        .insert({
            "name": doctor.name,
            "crm": doctor.crm,
            "state": doctor.state,
            "city": doctor.city,
            "specialty": doctor.specialty,
            "rqe": doctor.rqe,
            "verified": doctor.verified,
        })
        .execute()
    )

    return response.data

@app.post("/doctors")
def create_doctor(doctor: DoctorCreate):
    print("DADOS RECEBIDOS:", doctor.dict())

    response = (
        supabase
        .table("doctors")
        .insert({
            "name": doctor.name,
            "crm": doctor.crm,
            "state": doctor.state,
            "city": doctor.city,
            "specialty": doctor.specialty,
            "rqe": doctor.rqe,
            "verified": doctor.verified,
        })
        .execute()
    )

    return response.data

@app.put("/doctors/{doctor_id}")
def update_doctor(doctor_id: str, doctor: DoctorCreate):
    response = (
        supabase
        .table("doctors")
        .update({
            "name": doctor.name,
            "crm": doctor.crm,
            "state": doctor.state,
            "city": doctor.city,
            "specialty": doctor.specialty,
            "rqe": doctor.rqe,
            "verified": doctor.verified,
        })
        .eq("id", doctor_id)
        .execute()
    )

    return response.data

@app.delete("/doctors/{doctor_id}")
def delete_doctor(doctor_id: str):
    response = (
        supabase
        .table("doctors")
        .delete()
        .eq("id", doctor_id)
        .execute()
    )

    return response.data