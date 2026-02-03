from sqlalchemy.orm import Session
from app.models import Address
from app.utils import haversine_distance

def create_address(db: Session, address_data):
    address = Address(**address_data.dict())
    db.add(address)
    db.commit()
    db.refresh(address)
    return address

def get_addresses(db: Session):
    return db.query(Address).all()

def update_address(db: Session, address_id: int, address_data):
    address = db.query(Address).filter(Address.id == address_id).first()
    if not address:
        return None

    for key, value in address_data.dict(exclude_unset=True).items():
        setattr(address, key, value)

    db.commit()
    db.refresh(address)
    return address

def delete_address(db: Session, address_id: int):
    address = db.query(Address).filter(Address.id == address_id).first()
    if not address:
        return None

    db.delete(address)
    db.commit()
    return address

def get_addresses_within_distance(db, latitude, longitude, distance_km):
    addresses = db.query(Address).all()
    result = []

    for address in addresses:
        distance = haversine_distance(
            latitude,
            longitude,
            address.latitude,
            address.longitude
        )
        if distance <= distance_km:
            result.append(address)

    return result