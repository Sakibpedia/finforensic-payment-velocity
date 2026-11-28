from finforensic_payment_velocity.velocity import analyze

def test_burst_flag():
    rows = [{"account": "A", "amount": 10} for _ in range(6)]
    assert analyze(rows, 5)["accounts"][0]["burst"] is True

def test_empty():
    assert analyze([])["accounts"] == []
