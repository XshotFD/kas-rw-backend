from fastAPI import FastAPI, HTTPException
from fastapi.middleware.cores import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from datetime import date

import mysql.connector
import os
from dotenv import load_dotenv

#load env from .env file
load_dotenv()

app = FastAPI(title="Kas RW Backend API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        databse=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

class TransactionBase(BaseModel):
    tanggal: date
    keterangan: str
    jenis: str
    jumlah: float

class updateTransaksi(BaseModel):
    tanggal: Optional[date] = None
    keterangan: Optional[str] = None
    jenis: Optional[str] = None
    jumlah: Optional[float] = None

@app.get("/")
def root():
    return {"Message": "Welcome to the Kas RW Backend API!"}

@app.post("/transaksi", status_code=201)
def create_transaction(transaction: TransactionBase):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO transaksi (tanggal, keterangan, jenis, jumlah) values(%s, %s, %s, %s)"
    values = (transaction.tanggal, transaction.keterangan, transaction.jenis, transaction.jumlah)
    cursor.execute(query, values)
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return {"id": new_id, "message": "Transaction created successfully!"}