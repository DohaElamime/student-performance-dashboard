import pandas as pd


def clean_data(df):
    """
    Nettoyage des données
    """

    # Supprimer les doublons
    df = df.drop_duplicates()

    # Supprimer les espaces dans les noms de colonnes
    df.columns = df.columns.str.strip()

    return df


def calculate_average(df):
    """
    Calcul de la moyenne générale
    """

    df["Moyenne"] = (
        df["Math"]
        + df["Physique"]
        + df["Francais"]
        + df["Anglais"]
    ) / 4

    return df


def add_result(df):
    """
    Ajouter Admis / Ajourné
    """

    df["Résultat"] = df["Moyenne"].apply(
        lambda x: "Admis" if x >= 10 else "Ajourné"
    )

    return df


def add_mention(df):
    """
    Ajouter la mention
    """

    def mention(note):

        if note >= 16:
            return "Très Bien"

        elif note >= 14:
            return "Bien"

        elif note >= 12:
            return "Assez Bien"

        elif note >= 10:
            return "Passable"

        else:
            return "Échec"

    df["Mention"] = df["Moyenne"].apply(mention)

    return df


def get_statistics(df):
    """
    Retourne les statistiques principales
    """

    stats = {

        "Nombre étudiants": len(df),

        "Âge moyen": round(df["Age"].mean(),2),

        "Moyenne générale": round(df["Moyenne"].mean(),2),

        "Meilleure note": round(df["Moyenne"].max(),2),

        "Pire note": round(df["Moyenne"].min(),2),

        "Ville la plus représentée": df["Ville"].mode()[0],

        "Taux de réussite": round(
            (df["Résultat"]=="Admis").mean()*100,
            2
        )
    }

    return stats