from decimal import Decimal, ROUND_HALF_UP
from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI(title='EnterpriseX Finance Service', version='1.0.0', description='Deterministic finance calculations; not tax or statutory advice.')
class LineItem(BaseModel):
    description: str = Field(min_length=1, max_length=160)
    quantity: int = Field(gt=0)
    unit_price: Decimal = Field(ge=0)
class InvoiceRequest(BaseModel):
    items: list[LineItem] = Field(min_length=1)
    tax_rate: Decimal = Field(default=Decimal('0'), ge=0, le=1)
@app.get('/health')
def health(): return {'status':'ok','service':'finance'}
@app.post('/calculate-invoice')
def calculate_invoice(payload: InvoiceRequest):
    subtotal=sum((x.quantity*x.unit_price for x in payload.items), Decimal('0'))
    tax=(subtotal*payload.tax_rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    total=(subtotal+tax).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    return {'currency':'INR','subtotal':str(subtotal.quantize(Decimal('0.01'))),'tax':str(tax),'total':str(total),'disclaimer':'Illustrative calculation only; configure jurisdiction-specific tax rules and professional review.'}
