from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def scale_data(data):

    scaler = StandardScaler()
    scaled = scaler.fit_transform(data)

    return scaled


def perform_clustering(data, k=3):

    model = KMeans(n_clusters=k, random_state=42)

    clusters = model.fit_predict(data)

    return clusters, model