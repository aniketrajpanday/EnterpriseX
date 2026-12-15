from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
def test_health(): assert client.get('/health').json()['status']=='ok'
def test_invoice_math():
    r=client.post('/calculate-invoice',json={'items':[{'description':'Widget','quantity':2,'unit_price':'100.00'}],'tax_rate':'0.18'})
    assert r.status_code==200 and r.json()['total']=='236.00'
def test_reject_negative_quantity():
    r=client.post('/calculate-invoice',json={'items':[{'description':'Bad','quantity':-1,'unit_price':'5'}]})
    assert r.status_code==422
