from fee import shipping_fee

def test_bangkok():
    assert shipping_fee(100, "Bangkok", 1) == 40

def test_free():
    assert shipping_fee(900, "Chiang Mai", 1) == 0
