#Product Categories and Category Filtering with FasAPI + MySQL
import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI,HTTPException,Depends,Query,Response
from mysql.connector import Error,MySQLConnection
from pydantic import BaseModel,ConfigDict,Field,model_validator
from decimal import Decimal
from pathlib import Path
from typing import Annotated,Literal
import os
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
app = FastAPI(title = "Ecommerce Product with Categories API - MYSQL")
#pydantic models

ProductName = Annotated[str,Field(min_length=2,max_length=50)]
Price = Annotated[Decimal,Field(gt=0,max_digits=10,
                                decimal_places=2)]
Stock = Annotated[int,Field(ge=0)]
class ProductInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    name:ProductName
    price:Price
    stock:Stock
class Product(ProductInput):
    id : int
class ProductPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name:ProductName | None = None
    price :Price | None = None
    stock : Stock | None = None
    #this will enforce patch body to have min 1 field
    @model_validator(mode="after")
    def validate_changes(self):
        changes = self.model_dump(exclude_unset=True)
        if not changes:
            raise ValueError("Provide at least one field to update")
        if any(value is None for value in changes.values()):
            raise ValueError("Updated fields cannot be null")
        return self
        