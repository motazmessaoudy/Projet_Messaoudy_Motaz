def lire_entier(message: str) -> int:
    """Lit et valide un entier saisi par l'utilisateur."""
    while True:
        valeur_str = input(message).strip()
        try:
            return int(valeur_str)
        except ValueError:
            print("Erreur : veuillez entrer un nombre entier valide (ex: 12, -8, 0).")


def calculer_pgcd(a: int, b: int) -> int:
    """Calcule le PGCD de deux entiers par l'algorithme d'Euclide."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def calculer_ppcm(a: int, b: int) -> int:
    """Calcule le PPCM de deux entiers à partir de leur PGCD."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // calculer_pgcd(a, b)


def afficher_resultats(a: int, b: int, pgcd: int, ppcm: int) -> None:
    """Affiche les résultats de manière claire et organisée."""
    print("\n" + "=" * 42)
    print(f"Nombres analysés : a = {a}, b = {b}")
    print(f"PGCD({a}, {b}) = {pgcd}")
    if a == 0 or b == 0:
        print(f"PPCM({a}, {b}) = {ppcm} (cas particulier : un des nombres est nul)")
    else:
        print(f"PPCM({a}, {b}) = {ppcm}")
    print("=" * 42 + "\n")


def main() -> None:
    """Point d'entrée principal du programme."""
    while True:
        print("\n=== Calcul du PGCD et du PPCM ===")
        a = lire_entier("Entrez le premier entier (a) : ")
        b = lire_entier("Entrez le deuxième entier (b) : ")

        pgcd = calculer_pgcd(a, b)
        ppcm = calculer_ppcm(a, b)
        afficher_resultats(a, b, pgcd, ppcm)

        continuer = input("Voulez-vous effectuer un autre calcul ? (o/n) : ").strip().lower()
        if continuer != "o":
            print("Fin du programme. Merci !")
            break


if __name__ == "__main__":
    main()# Mise a jour PGCD/PPCM
# Cas particuliers: 0 et negatifs
