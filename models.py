"""
Studio AF: Root Access - Data Models
Defines data structures for the POS system
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional

@dataclass
class Service:
    """Service model"""
    id: str
    name: str
    price: float
    duration: int  # in minutes
    description: str

@dataclass
class Product:
    """Product model"""
    id: str
    name: str
    price: float
    stock: int
    category: str

@dataclass
class Staff:
    """Staff member model"""
    id: str
    name: str
    role: str
    phone: str
    email: str

@dataclass
class Client:
    """Client model"""
    id: str
    name: str
    phone: str
    email: str
    notes: Optional[str] = ""

@dataclass
class SaleItem:
    """Sale item model"""
    type: str  # 'service' or 'product'
    item_id: str
    name: str
    quantity: int
    price: float

@dataclass
class Sale:
    """Sale transaction model"""
    id: str
    date: datetime
    client_id: str
    staff_id: str
    items: List[SaleItem]
    subtotal: float
    tip: float
    total: float
    payment_method: str
