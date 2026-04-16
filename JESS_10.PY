def ildizlar_soni(A, B, C):
    D = B**2 - 4*A*C
    if D > 0: return 2
    elif D == 0: return 1
    else: return 0

# Sinov: x^2 - 5x + 6 = 0 (D=1 > 0)
print(f"Ildizlar soni: {ildizlar_soni(1, -5, 6)}")