from ppc_metrics import metrics

def test_metrics():
    r = metrics(10000, 320, 256, 41, 1229.59)
    assert r["ctr_percent"] == 3.2
    assert r["cpc"] == 0.8
    assert r["roas"] > 4

def test_zero_clicks():
    r = metrics(1000, 0, 0, 0, 0)
    assert r["cpc"] == 0.0 and r["acos_percent"] == 0.0
