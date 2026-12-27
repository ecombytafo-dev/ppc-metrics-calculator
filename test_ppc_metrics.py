from ppc_metrics import metrics

def test_metrics():
    r = metrics(10000, 320, 256, 41, 1229.59)
    assert r["ctr_percent"] == 3.2
    assert r["cpc"] == 0.8
    assert r["roas"] > 4

def test_zero_clicks():
    r = metrics(1000, 0, 0, 0, 0)
    assert r["cpc"] == 0.0 and r["acos_percent"] == 0.0

def test_zero_impressions_rejected():
    try:
        metrics(0, 0, 0, 0, 0)
        assert False, "expected ValueError"
    except ValueError:
        pass

def test_negative_impressions_rejected():
    try:
        metrics(-100, 0, 0, 0, 0)
        assert False, "expected ValueError"
    except ValueError:
        pass

def test_negative_clicks_rejected():
    try:
        metrics(100, -1, 0, 0, 0)
        assert False, "expected ValueError"
    except ValueError:
        pass

def test_every_impression_clicked():
    r = metrics(500, 500, 250, 50, 1000)
    assert r["ctr_percent"] == 100
    assert r["cpc"] == 0.5 and r["conversion_rate_percent"] == 10
    assert r["acos_percent"] == 25 and r["roas"] == 4

def test_zero_orders():
    r = metrics(1000, 100, 50, 0, 0)
    assert r["conversion_rate_percent"] == 0 and r["roas"] == 0

def test_spend_with_no_revenue():
    r = metrics(1000, 100, 50, 0, 0)
    assert r["cpc"] == 0.5 and r["roas"] == 0

def test_rounding_to_two_decimals():
    r = metrics(3, 1, 1, 1, 3)
    assert r["ctr_percent"] == 33.33
    assert r["acos_percent"] == 33.33 and r["roas"] == 3

def test_large_numbers():
    r = metrics(10_000_000, 250_000, 500_000, 20_000, 2_000_000)
    assert r["ctr_percent"] == 2.5 and r["cpc"] == 2
    assert r["conversion_rate_percent"] == 8
    assert r["acos_percent"] == 25 and r["roas"] == 4

def test_negative_spend_rejected():
    try:
        metrics(1000, 100, -50, 5, 200)
        assert False, "expected ValueError for negative spend"
    except ValueError:
        pass

def test_negative_orders_rejected():
    try:
        metrics(1000, 100, 50, -5, 200)
        assert False, "expected ValueError for negative orders"
    except ValueError:
        pass

def test_negative_revenue_rejected():
    try:
        metrics(1000, 100, 50, 5, -200)
        assert False, "expected ValueError for negative revenue"
    except ValueError:
        pass

def test_clicks_cannot_exceed_impressions():
    try:
        metrics(100, 150, 50, 5, 200)
        assert False, "expected ValueError when clicks exceed impressions"
    except ValueError:
        pass

def test_fractional_counts_rejected():
    try:
        metrics(1000.5, 100, 50, 5, 200)
        assert False, "expected ValueError for fractional impressions"
    except ValueError:
        pass

def test_non_numeric_input_rejected():
    try:
        metrics("1000", 100, 50, 5, 200)
        assert False, "expected ValueError for string impressions"
    except ValueError:
        pass
