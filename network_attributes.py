import networkx as nx

network = nx.read_graphml("graph5.graphml")

degree_centrality = nx.degree_centrality(network)
eigenvector_centrality = nx.eigenvector_centrality(network)
katz_centrality = nx.katz_centrality(network)
betweenness_centrality = nx.betweenness_centrality(network)
closeness_centrality = nx.closeness_centrality(network)
pagerank = nx.pagerank(network)

clustering_coefficient = nx.clustering(network)

diameter = nx.diameter(network)
radius = nx.radius(network)

degree_distribution = [d for n, d in network.degree()]

is_connected = nx.is_connected(network)

print(degree_centrality)
print(eigenvector_centrality)
print(katz_centrality)
print(betweenness_centrality)
print(closeness_centrality)
print(pagerank)

print(clustering_coefficient)

print(diameter)
print(radius)

print(degree_distribution)

print(is_connected)
