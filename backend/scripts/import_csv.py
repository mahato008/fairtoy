import csv
from sqlalchemy import select
from app.security import hash_password
from pathlib import Path
from decimal import Decimal
from app.database import SessionLocal
from app.models import (
    Finisher,
    Supplier,
    Factory,
    Part,
    PartSource,
    Toy,
    BillOfMaterials,
    User,
)


DATA_DIR = Path(__file__).resolve().parent.parent / "data"

#----------------------------------------------------------------------------------------------------  
def read_csv(filename):
    with open( DATA_DIR / filename, mode="r",encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

# Import Finishers
def import_finishers(db):
    rows = read_csv("finishers.csv")

    for row in rows:
        finisher = Finisher(finisher_id=row["finisher_id"],finisher_name=row["finisher_name"], hq_country=row["hq_country"])

        db.merge(finisher)
    db.flush()
    print(f"Finishers imported: {len(rows)}")   


#----------------------------------------------------------------------------------------------------  
# Main import function
def import_csv():
    with SessionLocal() as db:
        try:
            import_finishers(db)
            import_suppliers(db)
            import_factories(db)
            import_parts(db)
            import_part_sources(db)
            import_toys(db)
            import_bill_of_materials(db)
            import_users(db)

            db.commit()
            print("Data imported successfully.")

        except Exception:
            db.rollback()
            raise


#----------------------------------------------------------------------------------------------------  
def import_suppliers(db):
    rows = read_csv("suppliers.csv")

    for row in rows:
        supplier = Supplier(
            supplier_id=row["supplier_id"],
            supplier_name=row["supplier_name"],
            hq_country=row["hq_country"]
        )

        db.merge(supplier)

    db.flush()
    print(f"Suppliers imported: {len(rows)}")         

#----------------------------------------------------------------------------------------------------  
def import_factories(db):
    rows = read_csv("factories.csv")

    for row in rows:
        factory = Factory(
            factory_id=row["factory_id"],
            supplier_id=row["supplier_id"],
            factory_name=row["factory_name"],
            address_line=row["address_line"] or None,
            city=row["city"] or None,
            country=row["country"]
        )

        db.merge(factory)

    db.flush()
    print(f"Factories imported: {len(rows)}")

#----------------------------------------------------------------------------------------------------  
def import_parts(db):
    rows = read_csv("parts.csv")
    unique_parts = {}

    for row in rows:
        part_id = row["part_id"]
        part_name = row["part_name"]

        if part_id in unique_parts:
            if unique_parts[part_id] != part_name:
                raise ValueError(
                    f"Conflicting names for part {part_id}"
                )

        unique_parts[part_id] = part_name

    for part_id, part_name in unique_parts.items():
        part = Part(
            part_id=part_id,
            part_name=part_name
        )

        db.merge(part)

    db.flush()
    print(f"Parts imported: {len(unique_parts)}")

#----------------------------------------------------------------------------------------------------      
def import_part_sources(db):
    rows = read_csv("parts.csv")

    for row in rows:
        factory = db.get(Factory, row["factory_id"])

        if factory is None:
            raise ValueError(
                f"Unknown factory: {row['factory_id']}"
            )

        if factory.supplier_id != row["supplier_id"]:
            raise ValueError(
                f"Supplier mismatch for factory {row['factory_id']}"
            )

        part_source = PartSource(
            part_id=row["part_id"],
            factory_id=row["factory_id"],
            unit_cost_usd=Decimal(row["unit_cost_usd"])
        )

        db.merge(part_source)

    db.flush()
    print(f"Part sources processed: {len(rows)}")
#----------------------------------------------------------------------------------------------------  
def import_toys(db):
    rows = read_csv("toys.csv")

    for row in rows:
        toy = Toy(
            toy_id=row["toy_id"],
            finisher_id=row["finisher_id"],
            toy_name=row["toy_name"],
            retail_price_usd=Decimal(row["retail_price_usd"]),
            units_per_year=int(row["units_per_year"])
        )

        db.merge(toy)

    db.flush()
    print(f"Toys imported: {len(rows)}")    
#----------------------------------------------------------------------------------------------------  
def import_bill_of_materials(db):
    toys = read_csv("toys.csv")
    rows = read_csv("bill_of_materials.csv")

    count = 0

    for row in rows:
        found = False

        for toy in toys:
            if row["toy_id"] == toy["toy_id"]:

                bom = BillOfMaterials(
                    toy_id=row["toy_id"],
                    finisher_id=toy["finisher_id"],
                    part_id=row["part_id"],
                    quantity=int(row["quantity"])
                )

                db.merge(bom)
                count += 1
                found = True

        if not found:
            raise ValueError(f"Unknown toy: {row['toy_id']}")

    db.flush()
    print(f"BOM records processed: {count}")  

#----------------------------------------------------------------------------------------------------  
def import_users(db):
    rows = read_csv("finishers.csv")
    count = 0

    for row in rows:
        finisher_id = row["finisher_id"]

        user_count = 2 if finisher_id in ["FIN-001", "FIN-002"] else 1

        for i in range(1, user_count + 1):
            username = f"{finisher_id.lower()}-user{i}"

            existing_user = db.scalar(select(User).where(User.username == username))

            if existing_user is not None:
                continue

            user = User(
                username=username,
                password_hash=hash_password("FairToy123!"),
                finisher_id=finisher_id
            )

            db.add(user)
            count += 1

    db.flush()
    print(f"New users created: {count}")


#----------------------------------------------------------------------------------------------------    
if __name__ == "__main__":
    import_csv()        