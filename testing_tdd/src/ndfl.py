TIERS = [
    (50_000_000, 9_400_000, 0.22),
    (20_000_000, 3_400_000, 0.20),
    ( 5_000_000,   702_000, 0.18),
    ( 2_400_000,   312_000, 0.15),
    (          0,        0, 0.13),
]

def calculate_ndfl(income):
    for start, addition, taxrate in TIERS:
        if income > start:
            return addition + (income - start) * taxrate
    return 0
