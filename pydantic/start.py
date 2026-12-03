from typing import Optional
from pydantic import BaseModel, Field

class Product(BaseModel):
    id: int
    name: str = Field()
    price: int
    in_stock: bool = True # default value

class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        example="Hitesh Choudhary"
    )
    department: Optional[str] = 'General'
    salary: float = Field(..., ge=10000)