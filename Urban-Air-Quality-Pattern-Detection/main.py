from src.preprocessing import load_data, clean_data
from src.clustering import scale_data, perform_clustering
from src.visualization import plot_clusters

# load dataset
data = load_data("data/air_quality.csv")

# clean dataset
cleaned = clean_data(data)

# scale data
scaled = scale_data(cleaned)

# apply clustering
clusters, model = perform_clustering(scaled)

# add clusters to dataset
cleaned['Cluster'] = clusters

# visualize
plot_clusters(cleaned, clusters)

# show cluster averages
print(cleaned.groupby('Cluster').mean())