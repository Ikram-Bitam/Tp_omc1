def add_mod(a, b, n):
    return (a + b) % n

def groupe_additif(n):
    print(f"Les éléments du groupe additif Z/{n}Z sont :")
    elements = [i for i in range(n)]
    print(elements)
    print("\nTable d’addition modulaire :")
    for a in range(n):
        row = []
        for b in range(n):
            row.append(add_mod(a, b, n))

        print(row)
groupe_additif(8)
