import sys

import numpy as np
import pytest

from shaded.band_projection_matrix import visualize_buckets
from shaded.chained_spectral_projector import learn_chain_proj_matrix


def test_chained_projection_without_plot_extras(monkeypatch):
    monkeypatch.setitem(sys.modules, "oplot", None)
    monkeypatch.setitem(sys.modules, "matplotlib", None)
    spectra = np.array([[1.0, 2.0], [3.0, 2.0], [5.0, 2.0]])
    chain = ({"type": "pca", "args": {"n_components": 1}},)

    projection = learn_chain_proj_matrix(spectra, chain=chain)

    assert projection.shape == (2, 1)
    np.testing.assert_allclose(np.abs(projection[:, 0]), [1.0, 0.0])


def test_plotting_without_matplotlib_explains_extra(monkeypatch):
    monkeypatch.setitem(sys.modules, "matplotlib", None)
    monkeypatch.delitem(sys.modules, "matplotlib.pyplot", raising=False)

    with pytest.raises(ImportError, match=r"pip install.*shaded\[plot\]"):
        visualize_buckets([[0, 1], [2, 3]])
