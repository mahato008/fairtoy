from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.authentication import get_current_user

from app.models import (
    Toy,
    User,
    BillOfMaterials,
    Part,
    PartSource,
    Factory,
    Supplier,
    SupplierFlag,
)

from app.schemas import (
    ToyResponse,
    ToyDetailResponse,
    ToyPartResponse,
    PartSourceResponse,
)

router = APIRouter(prefix="/toys", tags=["Toys"])


def get_flagged_supplier_ids(finisher_id: str, db: Session):
    return set(
        db.scalars(
            select(SupplierFlag.supplier_id)
            .where(SupplierFlag.finisher_id == finisher_id)
        ).all()
    )


@router.get("", response_model=list[ToyResponse])
def get_toys(
    affected: bool = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    finisher_id = current_user.finisher_id

    toys = db.scalars(
        select(Toy)
        .where(Toy.finisher_id == finisher_id)
    ).all()

   # A toy is affected if any known supply path leads to a flagged supplier.
    affected_toy_ids = set(
        db.scalars(
            select(BillOfMaterials.toy_id)
            .join(
                PartSource,
                BillOfMaterials.part_id == PartSource.part_id
            )
            .join(
                Factory,
                PartSource.factory_id == Factory.factory_id
            )
            .join(
                SupplierFlag,
                Factory.supplier_id == SupplierFlag.supplier_id
            )
            .where(
                BillOfMaterials.finisher_id == finisher_id,
                SupplierFlag.finisher_id == finisher_id
            )
            .distinct()
        ).all()
    )

    result = []

    for toy in toys:
        is_affected = toy.toy_id in affected_toy_ids

        if affected and not is_affected:
            continue

        result.append(
            ToyResponse(
                toy_id=toy.toy_id,
                toy_name=toy.toy_name,
                retail_price_usd=toy.retail_price_usd,
                units_per_year=toy.units_per_year,
                is_affected=is_affected
            )
        )

    return result


@router.get("/{toy_id}", response_model=ToyDetailResponse)
def get_toy_details(
    toy_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
  # Use both IDs to prevent access to another Finishers toy.
    toy = db.get(Toy, (toy_id, current_user.finisher_id))

    if toy is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Toy not found"
        )

    flagged_supplier_ids = get_flagged_supplier_ids(
        current_user.finisher_id, db
    )

    # Outer joins preserve parts without manufacturing sources.
    rows = db.execute(
        select(
            BillOfMaterials,
            Part,
            PartSource,
            Factory,
            Supplier
        )
        .select_from(BillOfMaterials)
        .join(Part, BillOfMaterials.part_id == Part.part_id)
        .outerjoin(PartSource, Part.part_id == PartSource.part_id)
        .outerjoin(Factory, PartSource.factory_id == Factory.factory_id)
        .outerjoin(Supplier, Factory.supplier_id == Supplier.supplier_id)
        .where(
            BillOfMaterials.toy_id == toy_id,
            BillOfMaterials.finisher_id == current_user.finisher_id
        )
    ).all()

    parts = {}
    is_affected = False

    for bom, part, source, factory, supplier in rows:

        if part.part_id not in parts:
            parts[part.part_id] = ToyPartResponse(
                part_id=part.part_id,
                part_name=part.part_name,
                quantity=bom.quantity,
                sources=[]
            )

        if source is None or factory is None or supplier is None:
            continue

        is_flagged = supplier.supplier_id in flagged_supplier_ids

        if is_flagged:
            is_affected = True

        parts[part.part_id].sources.append(
            PartSourceResponse(
                factory_id=factory.factory_id,
                factory_name=factory.factory_name,
                supplier_id=supplier.supplier_id,
                supplier_name=supplier.supplier_name,
                unit_cost_usd=source.unit_cost_usd,
                is_flagged=is_flagged
            )
        )

    return ToyDetailResponse(
        toy_id=toy.toy_id,
        toy_name=toy.toy_name,
        retail_price_usd=toy.retail_price_usd,
        units_per_year=toy.units_per_year,
        is_affected=is_affected,
        parts=list(parts.values())
    )