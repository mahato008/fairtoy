from pydantic import BaseModel, ConfigDict
from decimal import Decimal


class LoginRequest(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: int
    username: str
    finisher_id: str


class ToyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    toy_id: str
    toy_name: str
    retail_price_usd: Decimal
    units_per_year: int
    is_affected: bool


class PartSourceResponse(BaseModel):
    factory_id: str
    factory_name: str
    supplier_id: str
    supplier_name: str
    unit_cost_usd: Decimal
    is_flagged: bool


class ToyPartResponse(BaseModel):
    part_id: str
    part_name: str
    quantity: int
    sources: list[PartSourceResponse]


class ToyDetailResponse(ToyResponse):
    parts: list[ToyPartResponse]


class SupplierResponse(BaseModel):
    supplier_id: str
    supplier_name: str
    hq_country: str
    is_flagged: bool