# 🌐 Wikipedia Semantic Network Builder & Centrality Analyzer

A data mining and network analysis pipeline written in Python. The application recursively crawls Wikipedia articles starting from a seed topic, evaluates semantic correlation using Transformer embeddings, constructs a topological graph, and evaluates network centrality metrics using structural analysis tools.

---

## 🎓 Context
This project was developed as an academic assignment for the laboratory evaluation of the **Network Theory (Θεωρία Δικτύων)** course at the **Aristotle University of Thessaloniki (AUTh) / Αριστοτέλειο Πανεπιστήμιο Θεσσαλονίκης** during the Winter Semester of 2023.

---

## 🚀 Features

* **Recursive Semantic Web Crawling:** Utilizes a custom recursive function (`search_through_links`) to traverse Wikipedia hyperlinks starting from a given academic root topic.
* **Transformer-Based Filtering:** Employs the `all-MiniLM-L6-v2` Sentence-Transformer model to compute cosine similarity scores between the seed article and discovered pages, enforcing a strict correlation threshold ($\ge 0.7$) to eliminate off-topic noise.
* **Graph Modeling:** Generates network topologies saved in industry-standard `.graphml` syntax, fully compatible with advanced graph platforms.
* **Comprehensive Centrality Analytics:** Computes complex structural properties including Degree, Eigenvector, Katz, Betweenness, and Closeness centralities, alongside PageRank performance and clustering coefficients.
* **Visualization Ready:** Includes pre-configured workspace assets tailored for native force-directed layouts in Gephi.

---

## 🛠️ Script Architecture

### 1. Network Generation (`wiki_network.py`)
* Establishes `"Aristotle university of thessaloniki"` as the root seed node.
* Fetches live article payloads via the `wikipedia` API wrapper using built-in exception handling for ambiguous disambiguation routing.
* Compares deep semantic text representations via `util.cos_sim` to isolate highly-correlated academic domains (e.g., *University of Macedonia*, *International Hellenic University*, *University of Ioannina*).

### 2. Topological Analytics (`network_attributes.py`)
* Imports the structured pipeline artifact (`graph5.graphml`).
* Executes structural operations via `networkx` to isolate network properties, diameter constraints, and node influence vectors required by the course syllabus.

---

## 📊 Network Analysis & Insights

Based on the generated topology of the university ecosystem, the structural analysis yields the following insights:

* **Cohesion:** The network is completely connected (**fully coherent**), meaning a valid traversable path exists between any two filtered academic publications or institutions.
* **Significance & Centrality:** All extracted entities display a balanced high-importance profile. The node **Eigenvector centrality** hovers uniformly between `0.34` and `0.47`, mapping robust connectivity layouts. High **Vertex Centrality** values (`0.6` to `1.0`) demonstrate immediate clustering.
* **Katz Centrality:** Stable indexing confirms that each mapped node maintains multiple cross-linked references throughout the localized graph ecosystem.
* **Network Dimensions:** * **Radius:** `1` (The absolute minimum length of the shortest path between two closely-related articles).
  * **Diameter:** `2` (The maximum shortest path separation between any two extreme nodes within the cluster).
* **PageRank Index:** Achieves prominent ranking brackets (`0.7` to `1.0`), verifying that nodes are heavily reinforced by meaningful, high-authority academic backlinks rather than isolated hyperlinks.

---
