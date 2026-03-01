def transform(s):
    s["city"] = s["city"].upper()
    s["priority"] = "HIGH" if s["weight"] > 10 else "NORMAL"
    return s