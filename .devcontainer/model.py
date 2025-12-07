from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass(frozen=True)
class OrderLine:
    orderid: str
    sku: str
    qty: int


class Batch:
    def __init__(self, ref: str, sku: str, qty: int, eta: Optional[date]):
        self.reference = ref
        self.sku = sku
        self.qty = qty
        self.eta = eta
    
    def allocate(self, line: OrderLine) -> str:
        if self.can_allocate(line):
            self.available_quantity -= line.qty
    
    def can_allocate(self, line: OrderLine) -> bool:
        return self.sku == line.sku and self.qty >= line.qty
        