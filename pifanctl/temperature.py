def read() -> float:
    with open("/sys/class/thermal/thermal_zone0/temp") as f:
        try:
            temp = round(float(f.read().splitlines()[0]) / 1000)
        except Exception:
            temp = 0.0
        return temp
