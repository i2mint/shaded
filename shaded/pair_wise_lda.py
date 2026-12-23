"""
Pairwise LDA
"""

from sklearn.base import BaseEstimator, TransformerMixin
import numpy as np
from itertools import combinations, islice
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA

from shaded.linalg_utils import residue


class PairwiseLda(BaseEstimator, TransformerMixin):
    """
    A class finding the hyperplane spanning the lines found by LDA when trying to
    separate the pair of classes

    :param n_components: how many pairs to keep, the first ones in the order of the
        classes (by default, all)

    >>> from sklearn.datasets import load_iris
    >>> X, y = load_iris(return_X_y=True)  # 4 features, and 3 classes so 3 pairs
    >>> for n_components in (None, 2):
    ...     plda = PairwiseLda(n_components=n_components)
    ...     plda.fit(X, y)
    ...     print(plda.transform(X).shape)
    (150, 3)
    (150, 2)
    """

    def __init__(self, n_components=None):
        self.n_components = n_components

    # if normal is set to True, the projection vectors are taken in the residue of the previously found ones
    def fit(self, X, y, classes=None, normal=False):
        if classes is None:
            classes = np.unique(y)
        scalings_ = []
        pairs = islice(combinations(classes, 2), self.n_components)
        for pair_classes in pairs:
            pair_mask = np.isin(y, pair_classes)
            X_pair = X[pair_mask]
            y_pair = y[pair_mask]
            lda = LDA()
            lda.fit(X_pair, y_pair)
            scalings_.append(lda.scalings_.flatten())
            if normal:
                X = residue(lda.scalings_, X)
        self.proj_mat = np.array(scalings_).T

    def transform(self, X, y=None):
        return np.dot(X, self.proj_mat)
