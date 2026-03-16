import matplotlib.pyplot as plt

def plot_clusters(data, clusters):

    plt.scatter(data['PM2.5'], data['PM10'], c=clusters)

    plt.xlabel("PM2.5")
    plt.ylabel("PM10")

    plt.title("Air Quality Clusters")

    plt.show()