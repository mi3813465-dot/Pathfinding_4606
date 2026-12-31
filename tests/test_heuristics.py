from core.node import Node
from algorithms.heuristics import calculate_heuristic


def test_manhattan():
    assert calculate_heuristic(Node(0, 0), Node(3, 4), "Manhattan") == 7


def test_euclidean():
    assert calculate_heuristic(Node(0, 0), Node(3, 4), "Euclidean") == 5.0