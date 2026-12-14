from sqlalchemy import (
    String,
    Integer,
    Numeric,
    ForeignKey,
    ForeignKeyConstraint,
    CheckConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from decimal import Decimal

# Finisher Model--------------------
class Finisher(Base):
    __tablename__="finishers"

    finisher_id:     Mapped[str]=mapped_column(String, primary_key=True)
    finisher_name:   Mapped[str]=mapped_column(String, nullable=False)
    hq_country:      Mapped[str]=mapped_column(String, nullable=False)



# Supplier Model--------------------
class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id:     Mapped[str] = mapped_column( String, primary_key=True)
    supplier_name:   Mapped[str] = mapped_column(String)
    hq_country:      Mapped[str] = mapped_column(String)


# Factory Model--------------------
class Factory(Base):
    __tablename__ = "factories"

    factory_id:      Mapped[str] = mapped_column(String, primary_key=True)
    supplier_id:     Mapped[str] = mapped_column(ForeignKey("suppliers.supplier_id"))
    factory_name:    Mapped[str] = mapped_column(String)
    address_line:    Mapped[str | None] = mapped_column(String)
    city:            Mapped[str | None] = mapped_column(String)
    country:         Mapped[str] = mapped_column(String)



# Part Model--------------------
class Part(Base):
    __tablename__ = "parts"

    part_id:         Mapped[str] = mapped_column( String, primary_key=True)
    part_name:       Mapped[str] = mapped_column(String)   



# PartSource Model--------------------
class PartSource(Base):
    __tablename__ = "part_sources"

    part_id:         Mapped[str] = mapped_column(ForeignKey("parts.part_id"),primary_key=True)
    factory_id:      Mapped[str] = mapped_column(ForeignKey("factories.factory_id"), primary_key=True )
    unit_cost_usd:   Mapped[Decimal] = mapped_column( Numeric(10, 2))
    __table_args__ = (CheckConstraint("unit_cost_usd >= 0"),)



# Toy Model--------------------
class Toy(Base):
    __tablename__ = "toys"

    toy_id:           Mapped[str] = mapped_column( String, primary_key=True)
    finisher_id:      Mapped[str] = mapped_column(ForeignKey("finishers.finisher_id"), primary_key=True)
    toy_name:         Mapped[str] = mapped_column(String)
    retail_price_usd: Mapped[Decimal] = mapped_column( Numeric(10, 2))
    units_per_year:   Mapped[int] = mapped_column(Integer)
    __table_args__ = (CheckConstraint("retail_price_usd >= 0"), CheckConstraint("units_per_year >= 0"),)


# BillOfMaterials Model--------------------
class BillOfMaterials(Base):
    __tablename__ = "bill_of_materials"

    toy_id:       Mapped[str] = mapped_column( String, primary_key=True)
    finisher_id:  Mapped[str] = mapped_column( String, primary_key=True)
    part_id:      Mapped[str] = mapped_column( ForeignKey("parts.part_id"),primary_key=True)
    quantity:     Mapped[int] = mapped_column(Integer)
    __table_args__ = (ForeignKeyConstraint( ["toy_id", "finisher_id"],["toys.toy_id", "toys.finisher_id"]),CheckConstraint("quantity > 0"),)


# User Model--------------------
class User(Base):
    __tablename__ = "users"

    user_id:       Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username:      Mapped[str] = mapped_column( String, unique=True)
    password_hash: Mapped[str] = mapped_column(String)
    finisher_id:   Mapped[str] = mapped_column(ForeignKey("finishers.finisher_id"))


# SupplierFlag Model--------------------
class SupplierFlag(Base):
    __tablename__ = "supplier_flags"

    finisher_id:  Mapped[str] = mapped_column(ForeignKey("finishers.finisher_id"),primary_key=True)
    supplier_id:  Mapped[str] = mapped_column(ForeignKey("suppliers.supplier_id"),primary_key=True)