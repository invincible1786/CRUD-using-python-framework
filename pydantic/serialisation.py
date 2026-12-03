# 

from datetime import datetime
from typing import List
from pydantic import BaseModel, ConfigDict


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.strftime('%d-%m-%Y %H:%M:%S')}
    )


# create a user instance
user = User(
    id=1,
    name="hitesh",
    email="hitesh@hc.com",
    createdAt=datetime(2024, 3, 15, 14, 30),
    address=Address(
        street="123 something",
        city="Jaipur",
        postal_code="10001",
    ),
    tags=["admin", "subscriber"],
)

from datetime import datetime
from typing import List
from pydantic import BaseModel, ConfigDict


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.strftime('%d-%m-%Y %H:%M:%S')}
    )


# create a user instance
user = User(
    id=1,
    name="hitesh",
    email="hitesh@hc.com",
    createdAt=datetime(2024, 3, 15, 14, 30),
    address=Address(
        street="123 something",
        city="Jaipur",
        postal_code="10001",
    ),
    tags=["admin", "subscriber"],
)
