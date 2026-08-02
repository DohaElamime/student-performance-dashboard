import pandas as pd


def calculate_average(df):

    df["Average"] = (

        df["Math"]

        + df["Physique"]

        + df["Francais"]

        + df["Anglais"]

    ) / 4

    return df


def calculate_result(df):

    df["Result"] = df["Average"].apply(

        lambda x: "Passed"

        if x >= 10

        else "Failed"

    )

    return df


def calculate_mention(df):

    def mention(x):

        if x >= 16:

            return "Très Bien"

        elif x >= 14:

            return "Bien"

        elif x >= 12:

            return "Assez Bien"

        elif x >= 10:

            return "Passable"

        else:

            return "Échec"

    df["Mention"] = df["Average"].apply(mention)

    return df


def general_statistics(df):

    stats = {

        "Students": len(df),

        "Average Grade": round(df["Average"].mean(),2),

        "Highest Grade": round(df["Average"].max(),2),

        "Lowest Grade": round(df["Average"].min(),2),

        "Average Age": round(df["Age"].mean(),2),

        "Cities": df["Ville"].nunique(),

        "Classes": df["Classe"].nunique(),

        "Success Rate":

        round(

            (df["Result"]=="Passed").mean()*100,

            2

        )

    }

    return stats