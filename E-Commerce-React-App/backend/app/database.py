import os
from pathlib import Path
from typing import Annotated
import mysql.connector
from dotenv import load_dotenv
from fastapi import Depends,HTTPException
from mysql.connector import Error,MySQLConnection

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)
