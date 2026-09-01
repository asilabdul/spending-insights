def savings_rate(income: float, spent: float) -> float:
    if income <= 0:
        return 0.0
    return (income - spent) / income
