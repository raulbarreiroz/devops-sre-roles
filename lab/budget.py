from decimal import Decimal

def request_budget(good, total, target):
    if type(good) is not int or type(total) is not int or not 0 <= good <= total or total <= 0:
        raise ValueError("invalid request counts")
    target = Decimal(str(target))
    if not target.is_finite() or not Decimal(0) < target < Decimal(1):
        raise ValueError("target must be a fraction between zero and one")
    allowed = (Decimal(1) - target) * total
    failed = total - good
    return {"allowed": allowed, "failed": failed, "remaining": allowed-failed, "exhausted": failed >= allowed}
