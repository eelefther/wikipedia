import wikipedia
import networkx as nx
from sentence_transformers import SentenceTransformer, util
import pandas as pd
wikipedia.set_rate_limiting(rate_limit=True)
model = SentenceTransformer('all-MiniLM-L6-v2')


def valid_title(lin):
    try:
        wikipedia.page(lin)
        return True
    except wikipedia.exceptions.DisambiguationError:
        return False
    except wikipedia.exceptions.PageError:
        return False


def content_from_link(link):
    content = None
    if valid_title(link):
        title = link.split("/")[-1]
    else:
        return None
    try:
        content = wikipedia.page(title).content
    except wikipedia.exceptions.PageError:
        pass
    except wikipedia.exceptions.DisambiguationError as e:
        first_option = e.options[0]
        try:
            content = wikipedia.page(first_option).content
        except wikipedia.exceptions.DisambiguationError:
            content = None
    return content


def similarity_score(article1, article2):
    emb1 = model.encode(article1)
    emb2 = model.encode(article2)
    score = util.cos_sim(emb1, emb2)
    return score


subject = "Aristotle university of thessaloniki"
initial_article = wikipedia.page(subject).content
visited = set()
edges = []


def search_trough_links(title):
    if not valid_title(title):
        return

    if title in visited:
        return

    visited.add(title)
    article = wikipedia.page(title).content
    urls = wikipedia.page(title).links

    for url in urls:
        content_of_current = content_from_link(url)
        if content_of_current and similarity_score(initial_article, content_of_current) >= 0.7:
            similarity_str = ','.join(map(str, similarity_score(article, content_of_current)))
            edges.append((title, url, similarity_str))
            search_trough_links(url)


search_trough_links(subject)

dataframe = pd.DataFrame(edges, columns=['source_node', 'target_node', 'edge_weight'])
network = nx.from_pandas_edgelist(dataframe, 'source_node', 'target_node', ['edge_weight'])

nx.write_graphml_xml(network, "graph5.graphml")
