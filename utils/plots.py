import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# -----------------------------
# Configuration
# -----------------------------

sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["font.size"] = 11


# ==========================================================
# Histogramme
# ==========================================================

def plot_histogram(df):

    fig, ax = plt.subplots()

    sns.histplot(
        data=df,
        x="Average",
        bins=10,
        kde=True,
        color="royalblue",
        ax=ax,
    )

    ax.set_title("Distribution of Average Grades")
    ax.set_xlabel("Average")
    ax.set_ylabel("Students")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Nombre d'étudiants par ville
# ==========================================================

def plot_students_per_city(df):

    fig, ax = plt.subplots()

    sns.countplot(
        data=df,
        x="Ville",
        hue="Ville",
        palette="Blues",
        legend=False,
        ax=ax,
    )

    ax.set_title("Students per City")
    ax.set_xlabel("City")
    ax.set_ylabel("Students")

    plt.xticks(rotation=25)

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Moyenne par ville
# ==========================================================

def plot_average_per_city(df):

    fig, ax = plt.subplots()

    sns.barplot(
        data=df,
        x="Ville",
        y="Average",
        hue="Ville",
        palette="viridis",
        legend=False,
        ax=ax,
    )

    ax.set_title("Average Grade by City")

    plt.xticks(rotation=25)

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Moyenne par classe
# ==========================================================

def plot_average_per_class(df):

    fig, ax = plt.subplots()

    sns.barplot(
        data=df,
        x="Classe",
        y="Average",
        hue="Classe",
        palette="Set2",
        legend=False,
        ax=ax,
    )

    ax.set_title("Average Grade by Class")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Scatter Plot
# ==========================================================

def plot_scatter(df):

    fig, ax = plt.subplots()

    sns.scatterplot(
        data=df,
        x="Age",
        y="Average",
        hue="Sexe",
        s=120,
        palette="Set1",
        ax=ax,
    )

    ax.set_title("Age vs Average Grade")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Boxplot
# ==========================================================

def plot_box(df):

    fig, ax = plt.subplots()

    sns.boxplot(
        data=df,
        y="Average",
        color="skyblue",
        ax=ax,
    )

    ax.set_title("Average Grade Distribution")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Répartition Homme / Femme
# ==========================================================

def plot_gender(df):

    fig, ax = plt.subplots()

    gender = df["Sexe"].value_counts()

    ax.pie(
        gender,
        labels=gender.index,
        autopct="%1.1f%%",
        startangle=90,
    )

    ax.set_title("Gender Distribution")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Heatmap
# ==========================================================

def plot_heatmap(df):

    fig, ax = plt.subplots(figsize=(8, 6))

    corr = df.select_dtypes(include="number").corr()

    sns.heatmap(
        corr,
        annot=True,
        cmap="Blues",
        linewidths=0.5,
        ax=ax,
    )

    ax.set_title("Correlation Matrix")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Résultat
# ==========================================================

def plot_result(df):

    fig, ax = plt.subplots()

    sns.countplot(
        data=df,
        x="Result",
        hue="Result",
        palette="Set2",
        legend=False,
        ax=ax,
    )

    ax.set_title("Passed vs Failed")

    st.pyplot(fig)
    plt.close(fig)


# ==========================================================
# Mentions
# ==========================================================

def plot_mention(df):

    fig, ax = plt.subplots()

    sns.countplot(
        data=df,
        x="Mention",
        hue="Mention",
        palette="viridis",
        legend=False,
        ax=ax,
    )

    plt.xticks(rotation=20)

    ax.set_title("Student Mentions")

    st.pyplot(fig)
    plt.close(fig)