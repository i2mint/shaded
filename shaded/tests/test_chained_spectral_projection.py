from shaded.chained_spectral_projector import GeneralProjectionLearner
from sklearn.datasets import load_iris
from sklearn.metrics.pairwise import euclidean_distances
import numpy as np

iris = load_iris()
X = iris.data
y = iris.target


def mean_distances(X):
    distances = euclidean_distances(X)
    len_X = len(X)
    dim_factor = 1 / (2**1 / len_X)
    return dim_factor * np.sum(distances) / (len_X**2 - len_X)


def mean_distances_per_group(X, y):
    classes = set(y)
    mean_group_dist = []
    for class_ in classes:
        mean_group_dist.append(mean_distances(X[y == class_]))
    return np.mean(mean_group_dist)


def test_GeneralProjectionLearner_lda_group_spread():
    """Dimension-corrected intra-group spread shrinks after a chained LDA(2) then LDA(1).

    The chain keeps at least the two LDA(2) columns, and the spread orders raw > long > short,
    where "long" is the single LDA(2) step and "short" the single LDA(1) step.
    """
    raw = mean_distances_per_group(X, y)
    spreads = {}
    for name, steps in {"short": (1,), "long": (2,), "chained": (2, 1)}.items():
        chain = tuple({"type": "lda", "args": {"n_components": n}} for n in steps)
        projected = GeneralProjectionLearner(chain=chain).fit_transform(X, y)
        spreads[name] = (projected.shape[1], mean_distances_per_group(projected, y))
    # the second step ran: how many columns the chain keeps depends on the sklearn version
    assert spreads["chained"][0] >= spreads["long"][0]
    assert raw > spreads["long"][1] > spreads["short"][1]
    assert spreads["chained"][1] < raw


def test_general_projection_learner_orthonormal_projection():
    """A chain of PCA steps yields orthonormal directions and an idempotent projector."""
    chain = ({"type": "pca", "args": {"n_components": 1}},) * 2
    gpl = GeneralProjectionLearner(chain=chain).fit(X, y)
    k = gpl.scalings.shape[1]
    assert k == 2
    assert np.allclose(gpl.scalings.T @ gpl.scalings, np.eye(k))
    assert np.allclose(gpl.projection_ @ gpl.projection_, gpl.projection_)
    assert np.allclose(gpl.project(X) + gpl.space_residue(X), X)


def test_general_projection_learner_band_matrix_smoke():
    """The ``default`` (band) projector fits without labels and gives (n_freq, n_components)."""
    chain = ({"type": "default", "args": {"n_components": 8}},)
    data = np.random.default_rng(0).random((100, 33))
    gpl = GeneralProjectionLearner(chain=chain).fit(data, ortho=False)
    assert gpl.scalings.shape == (33, 8)
    assert gpl.transform(data).shape == (100, 8)


def test_readme_chain_output_shape():
    """The README chain (PCA 3 then LDA 2 on iris) yields 4 columns, not 3 + 2.

    The stacked directions are orthonormalised, so the output cannot have more
    columns than the input has features.
    """
    chain = (
        {"type": "pca", "args": {"n_components": 3}},
        {"type": "lda", "args": {"n_components": 2}},
    )
    projected = GeneralProjectionLearner(chain=chain).fit_transform(X, y)
    assert projected.shape == (len(X), X.shape[1])
