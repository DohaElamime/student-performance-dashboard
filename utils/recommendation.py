def generate_insights(df):

    insights = []

    average = round(df["Average"].mean(), 2)

    success = round(
        (df["Result"] == "Passed").mean() * 100,
        2
    )

    best_city = (
        df.groupby("Ville")["Average"]
        .mean()
        .idxmax()
    )

    best_class = (
        df.groupby("Classe")["Average"]
        .mean()
        .idxmax()
    )

    insights.append(f"📈 Average grade: {average}")
    insights.append(f"✅ Success rate: {success}%")
    insights.append(f"🏙 Best city: {best_city}")
    insights.append(f"🏫 Best class: {best_class}")

    return insights


def smart_analysis(df):

    analysis = []

    analysis.append(
        f"📊 Average grade: {df['Average'].mean():.2f}"
    )

    analysis.append(
        f"🏆 Highest grade: {df['Average'].max():.2f}"
    )

    analysis.append(
        f"📉 Lowest grade: {df['Average'].min():.2f}"
    )

    analysis.append(
        f"🏙 Best city: {df.groupby('Ville')['Average'].mean().idxmax()}"
    )

    analysis.append(
        f"🏫 Best class: {df.groupby('Classe')['Average'].mean().idxmax()}"
    )

    analysis.append(
        f"👨‍🎓 Total students: {len(df)}"
    )

    return analysis