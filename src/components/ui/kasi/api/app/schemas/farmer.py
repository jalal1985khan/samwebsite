from pydantic import BaseModel, field_validator
import re


class FarmerCreate(BaseModel):
    full_name: str
    phone: str
    village_id: str
    total_land_acres: float | None = None
    primary_crop: str | None = None
    secondary_crops: list[str] | None = None
    soil_type: str | None = None
    gps_lat: float | None = None
    gps_lng: float | None = None
    status: str = "lead"

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        cleaned = re.sub(r"\D", "", v)
        if len(cleaned) < 10:
            raise ValueError("Phone must have at least 10 digits")
        return cleaned


class FarmerUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    total_land_acres: float | None = None
    primary_crop: str | None = None
    secondary_crops: list[str] | None = None
    soil_type: str | None = None
    gps_lat: float | None = None
    gps_lng: float | None = None
    status: str | None = None


class FarmerResponse(BaseModel):
    id: str
    org_id: str
    full_name: str
    phone: str
    village_id: str
    total_land_acres: float | None
    primary_crop: str | None
    secondary_crops: list[str] | None
    soil_type: str | None
    gps_lat: float | None
    gps_lng: float | None
    status: str

    model_config = {"from_attributes": True}


class FarmerListResponse(BaseModel):
    data: list[FarmerResponse]
    pagination: dict
