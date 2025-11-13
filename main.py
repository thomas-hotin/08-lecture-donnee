"""Module de lecture de données et de manipulation de listes numériques."""

#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires


def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, mode="r", encoding="utf8") as file:
        for line in file:
            line = line.strip()
            if line != "":
                # les valeurs sont séparées par des ';' dans listes.csv
                l.append([int(x) for x in line.split(";")])
    return l


def get_list_k(data, k):
    """retourne la k-ième liste de la liste de listes data.

    Args:
        data (list): liste de listes
        k (int): indice de la liste à récupérer

    Returns:
        list: la liste d'indice k
    """
    l = data[k]
    return l


def get_first(l):
    """retourne le premier élément de la liste l."""
    return l[0]


def get_last(l):
    """retourne le dernier élément de la liste l."""
    return l[-1]


def get_max(l):
    """retourne le maximum de la liste l."""
    return max(l)


def get_min(l):
    """retourne le minimum de la liste l."""
    return min(l)


def get_sum(l):
    """retourne la somme des éléments de la liste l."""
    return sum(l)


#### Fonction principale


def main():
    """Fonction principale (tests manuels éventuels)."""
    # data = read_data(FILENAME)
    # for i, l in enumerate(data):
    #     print(i, l)
    # k = 37
    # print(k, get_list_k(data, 37))

if __name__ == "__main__":
    main()
