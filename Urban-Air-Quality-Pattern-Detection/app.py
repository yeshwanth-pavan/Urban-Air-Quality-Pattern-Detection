# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import StandardScaler
# from sklearn.cluster import KMeans

# st.title("Urban Air Quality Pattern Detection")

# # Upload dataset
# uploaded_file = st.file_uploader("Upload Air Quality Dataset", type=["csv"])

# if uploaded_file is not None:

#     data = pd.read_csv(uploaded_file)

#     st.subheader("Dataset Preview")
#     st.write(data.head())

#     features = data[['PM2.5','PM10','NO2','SO2','CO','O3']].dropna()

#     scaler = StandardScaler()
#     scaled_data = scaler.fit_transform(features)

#     kmeans = KMeans(n_clusters=3)
#     clusters = kmeans.fit_predict(scaled_data)

#     features['Cluster'] = clusters

#     st.subheader("Clustered Data")
#     st.write(features.head())

#     # Plot clusters
#     fig, ax = plt.subplots()
#     ax.scatter(features['PM2.5'], features['PM10'], c=clusters)
#     ax.set_xlabel("PM2.5")
#     ax.set_ylabel("PM10")
#     ax.set_title("Air Quality Clusters")

#     st.pyplot(fig)


# 2nd




# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.preprocessing import StandardScaler
# from sklearn.cluster import KMeans
# import plotly.express as px

# st.title("🌍 Urban Air Quality Pattern Detection")

# st.write("Analyze urban air pollution using Machine Learning clustering.")

# # Upload dataset
# file = st.file_uploader("Upload Air Quality Dataset", type=["csv"])

# if file is not None:

#     data = pd.read_csv(file)

#     st.subheader("Dataset Preview")
#     st.dataframe(data.head())

#     # Select features
#     features = data[['PM2.5','PM10','NO2','SO2','CO','O3']].dropna()

#     # Normalize data
#     scaler = StandardScaler()
#     scaled = scaler.fit_transform(features)

#     # Cluster slider
#     k = st.slider("Select Number of Clusters", 2, 6, 3)

#     kmeans = KMeans(n_clusters=k)
#     clusters = kmeans.fit_predict(scaled)

#     features['Cluster'] = clusters

#     st.subheader("Clustered Data")
#     st.write(features.head())

#     # Scatter plot
#     st.subheader("Pollution Cluster Visualization")

#     fig = px.scatter(
#         features,
#         x="PM2.5",
#         y="PM10",
#         color="Cluster",
#         title="Air Pollution Clusters"
#     )

#     st.plotly_chart(fig)

#     # Heatmap
#     st.subheader("Pollution Correlation Heatmap")

#     fig2, ax = plt.subplots()
#     sns.heatmap(features.corr(), annot=True, cmap="coolwarm", ax=ax)

#     st.pyplot(fig2)

#     # Cluster statistics
#     st.subheader("Cluster Statistics")

#     st.write(features.groupby("Cluster").mean())



# 3rd


# import streamlit as st
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# from sklearn.preprocessing import StandardScaler
# from sklearn.cluster import KMeans
# import plotly.express as px

# st.set_page_config(page_title="Air Quality Detection", layout="wide")

# st.title("🌍 Urban Air Quality Pattern Detection")
# st.write("Detect pollution patterns using Machine Learning clustering.")

# # Upload dataset
# file = st.file_uploader("Upload Air Quality Dataset", type=["csv"])

# if file is not None:

#     data = pd.read_csv(file)

#     st.subheader("Dataset Preview")
#     st.dataframe(data.head())

#     # Required pollution features
#     pollution_cols = ['PM2.5','PM10','NO2','SO2','CO','O3']

#     # Check columns exist
#     available_cols = [col for col in pollution_cols if col in data.columns]

#     if len(available_cols) < 2:
#         st.error("Dataset must contain pollution columns like PM2.5, PM10, NO2, SO2, CO, O3")
#     else:

#         # Clean dataset
#         data_clean = data.dropna(subset=available_cols)

#         features = data_clean[available_cols]

#         # Normalize data
#         scaler = StandardScaler()
#         scaled = scaler.fit_transform(features)

#         # Cluster selection
#         k = st.slider("Select Number of Clusters", 2, 6, 3)

#         # K-Means clustering
#         kmeans = KMeans(n_clusters=k, random_state=42)
#         clusters = kmeans.fit_predict(scaled)

#         data_clean['Cluster'] = clusters

#         st.subheader("Clustered Data Sample")
#         st.dataframe(data_clean.head())

#         # -----------------------
#         # Scatter Plot
#         # -----------------------

#         st.subheader("Pollution Cluster Visualization")

#         fig = px.scatter(
#             data_clean,
#             x=available_cols[0],
#             y=available_cols[1],
#             color="Cluster",
#             title="Pollution Clusters"
#         )

#         st.plotly_chart(fig, use_container_width=True)

#         # -----------------------
#         # Heatmap
#         # -----------------------

#         st.subheader("Pollution Correlation Heatmap")

#         fig2, ax = plt.subplots()

#         sns.heatmap(
#             data_clean[available_cols].corr(),
#             annot=True,
#             cmap="coolwarm",
#             ax=ax
#         )

#         st.pyplot(fig2)

#         # -----------------------
#         # Cluster Statistics
#         # -----------------------

#         st.subheader("Cluster Statistics")

#         cluster_stats = data_clean.groupby("Cluster")[available_cols].mean()

#         st.dataframe(cluster_stats)

#         # -----------------------
#         # Elbow Method
#         # -----------------------

#         st.subheader("Elbow Method (Optimal Clusters)")

#         wcss = []

#         for i in range(1,10):
#             km = KMeans(n_clusters=i, random_state=42)
#             km.fit(scaled)
#             wcss.append(km.inertia_)

#         fig3, ax = plt.subplots()

#         ax.plot(range(1,10), wcss, marker="o")

#         ax.set_xlabel("Number of Clusters")
#         ax.set_ylabel("WCSS")
#         ax.set_title("Elbow Method")

#         st.pyplot(fig3)

#         # -----------------------
#         # Map Visualization
#         # -----------------------

#         if "Latitude" in data_clean.columns and "Longitude" in data_clean.columns:

#             st.subheader("Pollution Map")

#             map_fig = px.scatter_mapbox(
#                 data_clean,
#                 lat="Latitude",
#                 lon="Longitude",
#                 color="Cluster",
#                 size=available_cols[0],
#                 zoom=3,
#                 mapbox_style="open-street-map",
#                 title="Air Pollution Clusters on Map"
#             )

#             st.plotly_chart(map_fig, use_container_width=True)

#         else:
#             st.info("Latitude and Longitude not found in dataset. Map visualization skipped.")



#4th


import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

st.title("Urban Air Quality Pattern Detection")

st.write("Upload an air quality dataset to analyze pollution patterns.")

# Upload dataset
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.subheader("Dataset Preview")
    st.dataframe(data.head())

    # # Dataset Information
    # st.subheader("Dataset Information")

    # st.write("Rows:", data.shape[0])
    # st.write("Columns:", data.shape[1])
    # st.write("Column Names:", list(data.columns))

    # Missing Values
    st.subheader("Missing Values")

    missing = data.isnull().sum()
    st.dataframe(missing)

    # Statistical Summary
    st.subheader("Statistical Summary")
    st.dataframe(data.describe())

    # Pollution Columns
    pollution_cols = ['PM2.5','PM10','NO2','SO2','CO','O3']

    available_cols = [col for col in pollution_cols if col in data.columns]

    if len(available_cols) > 0:

        st.subheader("Average Pollution Levels")

        avg_pollution = data[available_cols].mean()

        st.bar_chart(avg_pollution)

    # Pollution Distribution
    if 'PM2.5' in data.columns:

        st.subheader("PM2.5 Distribution")

        fig, ax = plt.subplots()
        data['PM2.5'].hist(bins=30, ax=ax)

        ax.set_title("PM2.5 Distribution")

        st.pyplot(fig)

    # Correlation Heatmap
    st.subheader("Correlation Heatmap")

    fig2, ax2 = plt.subplots()

    sns.heatmap(data.corr(numeric_only=True), annot=True, cmap="coolwarm", ax=ax2)

    st.pyplot(fig2)

    # Area Wise Analysis
    if "City" in data.columns:

        st.subheader("Area-wise Pollution Analysis")

        city_avg = data.groupby("City")["PM2.5"].mean().sort_values(ascending=False)

        st.bar_chart(city_avg)

        st.subheader("Area-wise Pollution Table")

        city_table = data.groupby("City")[available_cols].mean()

        st.dataframe(city_table)

        most_polluted = city_avg.idxmax()

        st.write("Most Polluted Area:", most_polluted)

    # Machine Learning Clustering

    if len(available_cols) > 1:

        st.subheader("K-Means Clustering")

        data_clean = data.dropna(subset=available_cols)

        scaler = StandardScaler()

        X_scaled = scaler.fit_transform(data_clean[available_cols])

        # Elbow Method
        st.subheader("Elbow Method")

        inertia = []

        K = range(1,10)

        for k in K:
            model = KMeans(n_clusters=k, random_state=42)
            model.fit(X_scaled)
            inertia.append(model.inertia_)

        fig3, ax3 = plt.subplots()

        ax3.plot(K, inertia, marker='o')

        ax3.set_xlabel("Number of Clusters")
        ax3.set_ylabel("Inertia")

        st.pyplot(fig3)

        # Apply KMeans
        kmeans = KMeans(n_clusters=3, random_state=42)

        clusters = kmeans.fit_predict(X_scaled)

        data_clean["Cluster"] = clusters

        st.subheader("Clustered Data")
        st.dataframe(data_clean.head())

        # Cluster Visualization
        if "PM2.5" in data_clean.columns and "PM10" in data_clean.columns:

            st.subheader("Cluster Visualization")

            fig4 = px.scatter(
                data_clean,
                x="PM2.5",
                y="PM10",
                color="Cluster",
                title="Pollution Clusters"
            )

            st.plotly_chart(fig4)

        # Map Visualization (Optional)

        if "Latitude" in data_clean.columns and "Longitude" in data_clean.columns:

            st.subheader("Pollution Map")

            fig5 = px.scatter_mapbox(
                data_clean,
                lat="Latitude",
                lon="Longitude",
                color="Cluster",
                hover_name="City" if "City" in data_clean.columns else None,
                zoom=4,
                mapbox_style="open-street-map"
            )

            st.plotly_chart(fig5)

        else:

            st.info("Latitude and Longitude not found. Map visualization skipped.")

else:

    st.info("Please upload a CSV dataset to start analysis.")