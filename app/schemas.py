from pydantic import BaseModel, Field

class AddressCreate(BaseModel):
    name: str = Field(..., min_length=2)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)

class AddressUpdate(BaseModel):
    name: str | None = None
    latitude: float | None = Field(None, ge=-90, le=90)
    longitude: float | None = Field(None, ge=-180, le=180)

class AddressResponse(AddressCreate):
    id: int

    class Config:
        orm_mode = True