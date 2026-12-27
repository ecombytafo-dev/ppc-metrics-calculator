"""PPC metrics calculator: CTR, CPC, CVR, ACOS and ROAS."""

def metrics(impressions, clicks, spend, orders, revenue):
    if impressions <= 0 or clicks < 0:
        raise ValueError("impressions must be > 0 and clicks >= 0")
    ctr = clicks / impressions * 100
    cpc = spend / clicks if clicks else 0.0
    cvr = orders / clicks * 100 if clicks else 0.0
    acos = spend / revenue * 100 if revenue else 0.0
    roas = revenue / spend if spend else 0.0
    return {
        "ctr_percent": round(ctr, 2),
        "cpc": round(cpc, 2),
        "conversion_rate_percent": round(cvr, 2),
        "acos_percent": round(acos, 2),
        "roas": round(roas, 2),
    }

if __name__ == "__main__":
    print(metrics(impressions=10000, clicks=320, spend=256, orders=41, revenue=1229.59))
