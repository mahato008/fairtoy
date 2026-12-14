from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session


from app.database import get_db
from app.authentication import get_current_user
from app.schemas import SupplierResponse
from app.models import (
    User,
    Supplier,
    SupplierFlag,
    Factory,
    PartSource,
    BillOfMaterials
)

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])

def supplier_query(finisher_id: str):
    return (
        select(Supplier)
        .join(Factory, Supplier.supplier_id == Factory.supplier_id)
        .join(PartSource, Factory.factory_id == PartSource.factory_id)
        .join(
            BillOfMaterials,
            PartSource.part_id == BillOfMaterials.part_id
        )
        .where(BillOfMaterials.finisher_id == finisher_id)
        .distinct()
    )

def validate_supplier(
    supplier_id: str,
    finisher_id: str,
    db: Session
):
    supplier = db.scalar(
        supplier_query(finisher_id)
        .where(Supplier.supplier_id == supplier_id)
    )

    if supplier is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found"
        )

    return supplier


@router.get("", response_model=list[SupplierResponse])
def get_suppliers(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    suppliers = db.scalars(
    supplier_query(current_user.finisher_id)
    ).all()

    flagged_supplier_ids = set(
        db.scalars(
            select(SupplierFlag.supplier_id)
            .where(
                SupplierFlag.finisher_id == current_user.finisher_id
            )
        ).all()
    )

    return [
        SupplierResponse(
            supplier_id=supplier.supplier_id,
            supplier_name=supplier.supplier_name,
            hq_country=supplier.hq_country,
            is_flagged=supplier.supplier_id in flagged_supplier_ids
        )
        for supplier in suppliers
    ]

@router.put("/{supplier_id}/flag")
def flag_supplier(
    supplier_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    validate_supplier(
        supplier_id,
        current_user.finisher_id,
        db
    )

    existing_flag = db.get(
        SupplierFlag,
        (current_user.finisher_id, supplier_id)
    )

    if existing_flag is None:
        flag = SupplierFlag(
            finisher_id=current_user.finisher_id,
            supplier_id=supplier_id
        )

        db.add(flag)
        db.commit()

    return {
        "supplier_id": supplier_id,
        "is_flagged": True
    }


@router.delete("/{supplier_id}/flag")
def unflag_supplier(
    supplier_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    validate_supplier(
        supplier_id,
        current_user.finisher_id,
        db
    )

    existing_flag = db.get(
        SupplierFlag,
        (current_user.finisher_id, supplier_id)
    )

    if existing_flag is not None:
        db.delete(existing_flag)
        db.commit()

    return {
        "supplier_id": supplier_id,
        "is_flagged": False
    }