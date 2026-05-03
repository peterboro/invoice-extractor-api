from pydantic import BaseModel, Field
from typing import List, Optional

class LineItem(BaseModel):
    description: str = Field(description="The name or description of the item purchased")
    quantity: Optional[float] = Field(default=1.0, description="Quantity of the item")
    unit_price: Optional[float] = Field(default=0.0, description="Price per unit of the item")
    total_price: float = Field(description="Total price for this line item")

class ExtractionResponse(BaseModel):
    merchant_name: Optional[str] = Field(description="Name of the vendor or merchant")
    date_of_issue: Optional[str] = Field(description="Date the receipt/invoice was issued")
    invoice_number: Optional[str] = Field(description="The receipt or invoice number if available")
    line_items: List[LineItem] = Field(description="An array of individual items purchased")
    subtotal: Optional[float] = Field(description="Total before tax")
    tax_amount: Optional[float] = Field(description="Total tax amount")
    currency: Optional[str] = Field(default="USD", description="Currency code, e.g., USD, EUR, KES")
    grand_total: float = Field(description="The final total paid")