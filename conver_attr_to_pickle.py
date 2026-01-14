import pickle
import numpy as np
import networkx as nx


def parse_attr_file(attr_content):

    node_attrs = {}
    lines = attr_content.strip().split('\n')

    for line in lines:
        parts = line.split()
        if len(parts) >= 2:
            node_id = int(parts[0])
            attr_value = parts[1]
            node_attrs[node_id] = attr_value

    return node_attrs


def parse_links_file(links_content):
    edges = []
    lines = links_content.strip().split('\n')

    for line in lines:
        parts = line.split()
        if len(parts) >= 2:
            source = int(parts[0])
            target = int(parts[1])
            edges.append((source, target))

    return edges


def create_graph_from_data(attr_content, links_content):
    node_attrs = parse_attr_file(attr_content)
    edges = parse_links_file(links_content)
    G = nx.DiGraph()
    for node_id, attr_value in node_attrs.items():
        G.add_node(node_id, attr=attr_value)
    G.add_edges_from(edges)

    return G


def save_graph_to_pickle(graph, filename):
    with open(filename, 'wb') as f:
        pickle.dump(graph, f)


def load_graph_from_pickle(filename):
    with open(filename, 'rb') as f:
        graph = pickle.load(f)
    return graph





def convert_to_pickle(attr_file_path=None, links_file_path=None,
                      attr_content=None, links_content=None,
                      output_pickle_path="graph.pickle"):

    if attr_file_path:
        with open(attr_file_path, 'r') as f:
            attr_content = f.read()

    if links_file_path:
        with open(links_file_path, 'r') as f:
            links_content = f.read()

    G = create_graph_from_data(attr_content, links_content)

    save_graph_to_pickle(G, output_pickle_path)


    attrs = [data['attr'] for node, data in G.nodes(data=True)]
    unique_attrs = set(attrs)

    for attr_val in sorted(unique_attrs):
        count = sum(1 for a in attrs if a == attr_val)

    return G




if __name__ == "__main__":
    G = convert_to_pickle(
        attr_file_path="dataset/Email_EU_Core.attr",
        links_file_path="dataset/Email_EU_Core.txt",
        output_pickle_path="dataset/Email_EU_Core.pickle"
    )

