"""PairwiseLda projects on the LDA direction of each pair of classes."""

from itertools import combinations

import numpy as np
import pytest
from sklearn.datasets import load_iris
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

from shaded.chained_spectral_projector import GeneralProjectionLearner
from shaded.pair_wise_lda import PairwiseLda

X, y = load_iris(return_X_y=True)


def _expected(X, y):
    columns = []
    for pair in combinations(np.unique(y), 2):
        rows = np.isin(y, pair)
        scalings = LinearDiscriminantAnalysis().fit(X[rows], y[rows]).scalings_
        columns.append(X @ scalings[:, 0])
    return np.array(columns).T


@pytest.mark.parametrize("n_features", [4, 3, 2])  # 3: as many as there are pairs
@pytest.mark.parametrize("n_components, n_columns", [(None, 3), (2, 2), (5, 3)])
def test_a_column_for_each_pair(n_features, n_components, n_columns):
    data = X[:, :n_features]
    plda = PairwiseLda(n_components=n_components)
    plda.fit(data, y)
    projected = plda.transform(data)
    assert projected.shape == (len(data), n_columns)
    assert np.allclose(projected, _expected(data, y)[:, :n_columns])


def test_the_pairs_kept_follow_the_order_of_the_labels():
    names = np.array(["setosa", "versicolor", "virginica"])[y]
    plda = PairwiseLda(n_components=1)
    plda.fit(X, names)
    assert np.allclose(plda.transform(X), _expected(X, y)[:, :1])


def test_in_a_chain():
    chain = ({"type": "pairwise_lda", "args": {"n_components": 2}},)
    learner = GeneralProjectionLearner(chain=chain).fit(X, y)
    assert learner.scalings.shape == (4, 2)
