from pandas import read_csv
import pandas as pd
import streamlit as st
import seaborn as sns
from pandas.plotting import scatter_matrix
from matplotlib import pyplot as plt

st.set_page_config(page_title="Beans & Pods", layout="wide")

st.markdown(
    """
    <style>
    body, .stApp {
        background-color: #f8f9fa !important;
    }
    .main h1, .main h2, .main h3, .main h4, .main h5, .main h6 {
        color: #1565c0 !important;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    .stSidebar, .css-1d391kg, .css-1lcbmhc {
        background-color: #e3eafc !important;
    }
    .stButton>button {
        background-color: #1976d2;
        color: white;
        border-radius: 6px;
        border: none;
        padding: 0.5em 1.2em;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #1565c0;
        color: #fff;
    }
    .stDataFrame, .stTable {
        background-color: #fff !important;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(21,101,192,0.07);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.sidebar.title("Beans & Pods")
menu = st.sidebar.selectbox(
    "Navigation",
    ['Présentation', 'Exploration', 'Corrélations', 'Visualisations', 'Conclusions']
)

try:
    chemin = 'BeansDataSet.csv'
    data = read_csv(chemin)

    produits = ['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino']
    data['Total_Ventes'] = data[produits].sum(axis=1)
    index = [f'Transaction_{i}' for i in range(1, len(data) + 1)]
    data.index = index
except Exception as e:
    st.write(f'Erreur de lecture du fichier CSV : {e}')

st.markdown(
    """
    <div style='text-align:center; margin-bottom: 2em;'>
        <h1 style='color:#1565c0; font-size:2.8em;'>Story Telling : Beans & Pods</h1>
        <p style='color:#1976d2; font-size:1.2em;'>Analyse descriptive des ventes par canal, région et produit</p>
    </div>
    """,
    unsafe_allow_html=True
)

produits = ['Robusta', 'Arabica', 'Espresso', 'Lungo', 'Latte', 'Cappuccino']

if menu == 'Présentation':
    st.header('Affichage des données')
    st.dataframe(data)

elif menu == 'Exploration':
    st.subheader('Affichage des 10 premières transactions')
    st.dataframe(data.head(10))

    st.subheader('Affichage des 10 dernières transactions')
    st.dataframe(data.tail(10))

    st.subheader('Types des données')
    st.write(data.dtypes)

    st.subheader('Dimensions du dataset')
    st.write(f'Nombre de lignes : {data.shape[0]}')
    st.write(f'Nombre de colonnes : {data.shape[1]}')

    st.subheader('Distribution du canal')
    canal_count = data.groupby('Channel').size()
    st.write(canal_count)
    fig, ax = plt.subplots()
    data['Channel'].value_counts().plot(kind='bar', color=['#6A0DAD', '#9B59B6'], ax=ax)
    ax.set_xlabel('Canal')
    ax.set_ylabel('Nombre de transactions')
    st.pyplot(fig)

    st.subheader('Distribution de la région')
    region_count = data.groupby('Region').size()
    st.write(region_count)
    fig, ax = plt.subplots()
    data['Region'].value_counts().plot(kind='pie', autopct='%1.1f%%', ax=ax,
                                       colors=['#6A0DAD', '#9B59B6', '#D7BDE2'])
    ax.set_ylabel('')
    st.pyplot(fig)

    st.subheader('Statistiques descriptives')
    st.write(data[produits + ['Total_Ventes']].describe())

elif menu == 'Corrélations':
    st.header('Étude de corrélation')
    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(data[produits + ['Total_Ventes']].corr(), annot=True, cmap='Purples', fmt='.2f', ax=ax)
    st.pyplot(fig)

elif menu == 'Visualisations':
    st.header('Techniques de visualisation')

    st.subheader('Histogrammes')
    data[produits + ['Total_Ventes']].hist(bins=20, figsize=(14, 10), layout=(3, 3), grid=True,
                                            color='#9B59B6')
    st.pyplot(plt.gcf())
    plt.close('all')

    st.subheader('Boîtes à moustaches')
    data[produits].plot(kind='box', subplots=True, figsize=(14, 10), layout=(2, 3),
                        sharex=False, sharey=False, color='#6A0DAD')
    st.pyplot(plt.gcf())
    plt.close('all')

    st.subheader('Graphes de densité')
    data[produits].plot(kind='density', subplots=True, figsize=(14, 10), layout=(2, 3), sharex=False)
    st.pyplot(plt.gcf())
    plt.close('all')

    st.subheader('Scatter Matrix')
    scatter_matrix(data[produits], figsize=(14, 14), color='#6A0DAD')
    st.pyplot(plt.gcf())
    plt.close('all')

    st.subheader('Ventes moyennes par canal')
    moyenne_canal = data.groupby('Channel')[produits].mean()
    fig, ax = plt.subplots(figsize=(10, 6))
    moyenne_canal.plot(kind='bar', ax=ax, colormap='Purples')
    ax.set_xlabel('Canal')
    ax.set_ylabel('Ventes moyennes')
    st.pyplot(fig)

    st.subheader('Ventes totales par région')
    total_region = data.groupby('Region')[produits].sum()
    fig, ax = plt.subplots(figsize=(10, 6))
    total_region.plot(kind='bar', ax=ax, colormap='Purples')
    ax.set_xlabel('Région')
    ax.set_ylabel('Ventes totales')
    st.pyplot(fig)

else:
    st.header("Conclusions et recommandations")

    total_produits = data[produits].sum().sort_values(ascending=False)
    total_canal = data.groupby('Channel')['Total_Ventes'].sum().sort_values(ascending=False)
    total_region = data.groupby('Region')['Total_Ventes'].sum().sort_values(ascending=False)

    meilleur_produit = total_produits.index[0]
    meilleur_canal = total_canal.index[0]
    meilleure_region = total_region.index[0]

    st.subheader('Résultats principaux')
    st.write(f'Produit le plus vendu : {meilleur_produit}')
    st.write(f'Canal le plus performant : {meilleur_canal}')
    st.write(f'Région la plus performante : {meilleure_region}')

    st.subheader('Ventes totales par produit')
    st.dataframe(total_produits.reset_index().rename(columns={'index': 'Produit', 0: 'Ventes totales'}))

    st.subheader('Analyse')
    st.write(
        f"Le dataset contient {data.shape[0]} transactions. "
        f"Le canal le plus rentable est {meilleur_canal} et la région dominante est {meilleure_region}. "
        f"Le produit qui génère le plus de ventes est {meilleur_produit}."
    )

    st.subheader('Recommandations')
    st.write(
        f"1. Concentrer la campagne marketing sur le canal {meilleur_canal}.\n"
        f"2. Renforcer les efforts commerciaux dans la région {meilleure_region}.\n"
        f"3. Mettre en avant le produit {meilleur_produit} dans les promotions.\n"
        "4. Comparer les produits faibles avec les produits forts pour mieux cibler les offres."
    )

    st.subheader('Données additionnelles à collecter')
    st.write(
        "- Date de transaction\n"
        "- Prix unitaire par produit\n"
        "- Coût marketing par canal\n"
        "- Nombre de clients par région\n"
        "- Promotions appliquées\n"
        "- Type de client"
    )