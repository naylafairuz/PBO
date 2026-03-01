for n in range(2, 51):
    bilangan_prima = True
    for pembagi in range(2, int(n ** 0.5) +1):
        if n % pembagi == 0:
            bilangan_prima = False
            break
    
    if bilangan_prima:
        print(f"{n} ADALAH bilangan prima\n")
    else:
        print(f"{n} BUKAN bilangan prima\n")