import streamlit as st
import pandas as pd

from config import *

from utils.loader import load_data
from utils.cleaner import clean_dataset
from utils.statistics import (
    calculate_average,
    calculate_result,
    calculate_mention,
    general_statistics
)

from utils.recommendation import (
    generate_insights,
    smart_analysis
)

from utils.plots import (
    plot_histogram,
    plot_students_per_city,
    plot_average_per_city,
    plot_average_per_class,
    plot_scatter,
    plot_box,
    plot_gender,
    plot_heatmap,
    plot_result,
    plot_mention
)

from utils.exporter import export_pdf
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=APP_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded"
)
def load_css():

    with open("styles/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()
st.title("🎓 Student Performance Analytics Dashboard")

st.markdown(
"""
Analyse des performances des étudiants
avec Python • Pandas • Streamlit
"""
)

st.divider()
st.sidebar.image(
    "assets/logo.png",
    width=170
)

st.sidebar.title("Navigation")

menu = st.sidebar.radio(

    "Menu",

    [

        "🏠 Dashboard",

        "📊 Analytics",

        "📈 Charts",

        "📄 Report"

    ]

)
uploaded_file = st.sidebar.file_uploader(

    "Importer un CSV",

    type=["csv"]

)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

else:

    df = load_data(DEFAULT_DATASET)

df = clean_dataset(df)

df = calculate_average(df)

df = calculate_result(df)

df = calculate_mention(df)
st.sidebar.header("Filtres")

city = st.sidebar.multiselect(

    "Ville",

    df["Ville"].unique(),

    default=df["Ville"].unique()

)

gender = st.sidebar.multiselect(

    "Sexe",

    df["Sexe"].unique(),

    default=df["Sexe"].unique()

)

classe = st.sidebar.multiselect(

    "Classe",

    df["Classe"].unique(),

    default=df["Classe"].unique()

)

mention = st.sidebar.multiselect(

    "Mention",

    df["Mention"].unique(),

    default=df["Mention"].unique()

)
search = st.sidebar.text_input(

    "🔍 Rechercher un étudiant"

)

if search:

    df = df[

        df["Nom"]

        .str.contains(

            search,

            case=False

        )

    ]
age = st.sidebar.slider(

    "Âge",

    int(df["Age"].min()),

    int(df["Age"].max()),

    (

        int(df["Age"].min()),

        int(df["Age"].max())

    )

)

df = df[

    (df["Age"]>=age[0])

    &

    (df["Age"]<=age[1])

]
df = df[

    (df["Ville"].isin(city))

    &

    (df["Sexe"].isin(gender))

    &

    (df["Classe"].isin(classe))

    &

    (df["Mention"].isin(mention))

]
stats = general_statistics(df)
c1,c2,c3,c4 = st.columns(4)

c1.metric(

    "👨‍🎓 Students",

    stats["Students"]

)

c2.metric(

    "📈 Average",

    stats["Average Grade"]

)

c3.metric(

    "🏆 Best Grade",

    stats["Highest Grade"]

)

c4.metric(

    "✅ Success",

    f"{stats['Success Rate']} %"

)

st.divider()
if menu=="🏠 Dashboard":

    st.header("Dataset")

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )

    st.header("Quick Insights")

    insights = generate_insights(df)

    for i in insights:

        st.success(i)
elif menu=="📊 Analytics":

    st.header("Statistics")

    st.dataframe(

        df.describe(),

        use_container_width=True

    )

    st.subheader("Average by City")

    st.dataframe(

        df.groupby("Ville")["Average"].mean()

    )

    st.subheader("Average by Class")

    st.dataframe(

        df.groupby("Classe")["Average"].mean()

    )

    st.subheader("Automatic Analysis")

    for line in smart_analysis(df):

        st.info(line)
elif menu=="📈 Charts":

    tab1,tab2,tab3,tab4,tab5 = st.tabs(

        [

            "Histogram",

            "Scatter",

            "Cities",

            "Heatmap",

            "Others"

        ]

    )

    with tab1:

        plot_histogram(df)

    with tab2:

        plot_scatter(df)

    with tab3:

        plot_students_per_city(df)

        plot_average_per_city(df)

        plot_average_per_class(df)

    with tab4:

        plot_heatmap(df)

    with tab5:

        plot_gender(df)

        plot_box(df)

        plot_result(df)

        plot_mention(df)
elif menu=="📄 Report":

    st.header("Export")

    csv = df.to_csv(

        index=False

    ).encode()

    st.download_button(

        "⬇ Télécharger CSV",

        csv,

        "students.csv",

        "text/csv"

    )

    excel = "students.xlsx"

    df.to_excel(

        excel,

        index=False

    )

    with open(excel,"rb") as file:

        st.download_button(

            "📥 Télécharger Excel",

            file,

            "students.xlsx"

        )

    if st.button("Generate PDF Report"):

        export_pdf(stats)

        with open(

            "reports/report.pdf",

            "rb"

        ) as file:

            st.download_button(

                "Download PDF",

                file,

                "Student_Report.pdf"

            )
