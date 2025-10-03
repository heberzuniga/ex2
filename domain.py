import math

def reorder_point(daily_demand: float, lead_time_days: float, sigma_demand: float, z: float) -> int:
    """Calcula el punto de reorden (ROP) con stock de seguridad.
    - lead_time_days se redondea hacia arriba a días enteros.
    - ROP = ceil(daily_demand * lt + z * sigma_demand * sqrt(lt))
    - Valida parámetros >= 0.
    """
    for v in (daily_demand, lead_time_days, sigma_demand, z):
        if v < 0:
            raise ValueError("All parameters must be >= 0")
    lt = math.ceil(lead_time_days)
    base = daily_demand * lt
    safety = z * sigma_demand * math.sqrt(lt)
    rop = base + safety
    return max(0, math.ceil(rop))
