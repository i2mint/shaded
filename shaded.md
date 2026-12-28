> built 2026-12-28 06:12 UTC from ce39230 (master) · shaded 0.1.9. Details: build_info.json

# index.html.md

# shaded

**shaded** provides tools for linear spectral feature extraction and dimension reduction, with a focus on fast, interpretable projections for machine learning and signal processing.

---

## Features

- **PseudoLda**: Fast, approximate Linear Discriminant Analysis (LDA) using class centers.
- **PseudoPca**: Fast, approximate Principal Component Analysis (PCA) using random hyperplanes.
- **PairwiseLda**: LDA projections for every pair of classes.
- **Chained Spectral Projectors**: Compose multiple projection methods in sequence.
- **Band Projection Matrix**: Utilities for frequency band bucketing and projection.
- **Linear Algebra Utilities**: Null space, projection, and residue computations.

---

## Installation

```bash
pip install shaded
```

The core projection and bucketing functions do not require plotting tools.
To use `visualize_buckets`, install the optional plotting dependencies:

```bash
pip install "shaded[plot]"
```

For development and tests, use `pip install -e ".[dev]"` from a checkout.

---

## Usage Examples

### PseudoLda: Fast LDA-like Projection

```python
from shaded.pseudo_lda import PseudoLda
from sklearn.datasets import load_iris

X, y = load_iris(return_X_y=True)
plda = PseudoLda(n_components=2)
plda.fit(X, y)
X_proj = plda.transform(X)
print(X_proj.shape)  # (n_samples, 2)
```

### PseudoPca: Fast PCA-like Projection

```python
from shaded.pseudo_pca import PseudoPca

ppca = PseudoPca(n_components=2)
ppca.fit(X)
X_proj = ppca.transform(X)
print(X_proj.shape)  # (n_samples, 2)
```

### PairwiseLda: LDA for All Class Pairs

```python
from shaded.pair_wise_lda import PairwiseLda

pwlda = PairwiseLda(n_components=2)
pwlda.fit(X, y)
X_proj = pwlda.transform(X)
print(X_proj.shape)
```

### Chained Spectral Projectors

Chain multiple projections (e.g., PCA followed by LDA):

```python
from shaded.chained_spectral_projector import GeneralProjectionLearner

chain = (
    {'type': 'pca', 'args': {'n_components': 3}},
    {'type': 'lda', 'args': {'n_components': 2}},
)
gpl = GeneralProjectionLearner(chain=chain)
X_proj = gpl.fit_transform(X, y)
print(X_proj.shape)  # (150, 4) on iris
```

Each step is learned on the residue of the previous one and the stacked directions are orthonormalised, so the output has at most as many columns as the input has features (4 for iris), even though the chain asks for 3 + 2 = 5 components.

### Band Projection Matrix

Create frequency band buckets and projection matrices:

```python
from shaded.band_projection_matrix import make_band_proj_matrix

proj_matrix = make_band_proj_matrix(n_buckets=5, n_freq=20)
print(proj_matrix.shape)  # (5, 20)
```

---

## API Overview

- `PseudoLda`: Fast LDA-like projection for well-separated clusters.
- `PseudoPca`: Fast PCA-like projection using random hyperplanes.
- `PairwiseLda`: LDA projections for all class pairs.
- `GeneralProjectionLearner`: Chain and compose projections (PCA, LDA, etc.).
- `band_projection_matrix`: Create frequency band buckets and projection matrices.
- `linalg_utils`: Linear algebra helpers (null space, projection, residue).

---

## Testing

Unit tests are provided for core linear algebra and projection utilities. To run tests:

```bash
pytest shaded/tests/
```

---

## License

[Specify your license here]

---

Let me know if you want to add more advanced examples or further API details!


# api.html.md

# API reference

| [`shaded`](_autosummary/shaded.html.md#module-shaded)   | Tools to make linear spectral features   |
|-------------------------------------------------------------------------|------------------------------------------|


# _autosummary/shaded.html.md

# shaded

Tools to make linear spectral features

### Modules

| [`band_projection_matrix`](_autosummary/shaded.band_projection_matrix.html.md#module-shaded.band_projection_matrix)         | Band projection matrix      |
|----------------------------------------------------------------------------------------------------------------------|-----------------------------|
| [`chained_spectral_projector`](_autosummary/shaded.chained_spectral_projector.html.md#module-shaded.chained_spectral_projector) | Chained spectral projectors |
| [`linalg_utils`](_autosummary/shaded.linalg_utils.html.md#module-shaded.linalg_utils)                             | Linear algebra utils        |
| [`pair_wise_lda`](_autosummary/shaded.pair_wise_lda.html.md#module-shaded.pair_wise_lda)                           | Pairwise LDA                |
| [`pseudo_lda`](_autosummary/shaded.pseudo_lda.html.md#module-shaded.pseudo_lda)                                 | Pseudo LDA                  |
| [`pseudo_pca`](_autosummary/shaded.pseudo_pca.html.md#module-shaded.pseudo_pca)                                 | Pseudo PCA                  |
| [`util`](_autosummary/shaded.util.html.md#module-shaded.util)                                             | Util                        |


# _autosummary/shaded.band_projection_matrix.html.md

# shaded.band_projection_matrix

Band projection matrix

### Functions

| [`buckets_conversion`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.buckets_conversion)(buckets[, ...])              | Convert buckets in one scale to another through the conversion_function.                                                                                                                                                                                                                                                |
|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`hertz_to_mel`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.hertz_to_mel)(hertz)                             | convert a frequency given in hertz into mel                                                                                                                                                                                                                                                                             |
| [`make_band_matrix`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.make_band_matrix)(buckets[, n_freq])             | Given a list of n list of indices, make a matrix of size n by n_freq where the entries of row k are 0 everywhere except at the index in the k list of buckets, where the entries are the inverse of the length of that bucket                                                                                           |
| [`make_band_matrix_row`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.make_band_matrix_row)(list_entries, row_len)     | Makes a row for the spectral bucket matrix.                                                                                                                                                                                                                                                                             |
| [`make_band_proj_matrix`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.make_band_proj_matrix)([n_buckets, n_freq, ...]) | Uses make_buckets and make_band_matrix to make a band-based projection matrix                                                                                                                                                                                                                                           |
| [`make_buckets`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.make_buckets)([n_buckets, freqs_weighting, ...]) | Create greedily buckets starting by aggregating lower frequencies, when the sum of the frequencies values so far exceed the number of buckets created times the target average value for a single bucket, a new bucket is created with or without the last term according to which choice will be closest to the target |
| [`make_buckets_simple`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.make_buckets_simple)([n_bucket, ...])            |                                                                                                                                                                                                                                                                                                                         |
| [`mel_to_hertz`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.mel_to_hertz)(mel)                               | convert a frequency given in mel into hertz                                                                                                                                                                                                                                                                             |
| [`visualize_buckets`](_autosummary/shaded.band_projection_matrix.html.md#shaded.band_projection_matrix.visualize_buckets)(buckets[, cmap])              | Makes a plot of the buckets using a heatmap                                                                                                                                                                                                                                                                             |

### shaded.band_projection_matrix.buckets_conversion(buckets, conversion_function=<function hertz_to_mel>)

Convert buckets in one scale to another through the conversion_function.
For example, if the conversion_function is set to hertz_to_mel, the function fed with hertz buckets
will return the equivalent mel buckets.

* **Parameters:**
  * **buckets** – list of list of frequencies in one scale
  * **conversion_function** – a mapping from frequencies in one scale to another
* **Returns:**
  the converted buckets

### shaded.band_projection_matrix.hertz_to_mel(hertz)

convert a frequency given in hertz into mel

### shaded.band_projection_matrix.make_band_matrix(buckets, n_freq=1025)

Given a list of n list of indices, make a matrix of size n by n_freq where the entries of row k are 0
everywhere except at the index in the k list of buckets, where the entries are the inverse of the length
of that bucket

* **Parameters:**
  * **buckets** – a list of list containing the indices of non zero entries of the corresponding row
  * **n_freq** – the number of column of the matrix
* **Returns:**
  a len(buckets) by n_freq matrix

```pycon
>>> buckets = make_buckets(n_buckets=15, freqs_weighting=lambda x: np.log(x + 0.001), freq_range=(200, 1000))
>>> M = make_band_matrix(buckets, n_freq=1025)
>>> print(M.shape)
(15, 1025)
```

```pycon
>>> # the matrix sends each of the 200 first unitary vector to the zero vector (not below is not a mathematical proof of that, but solid clue)
>>> vec = [1] * 200 + [0] * (1025 - 200)
>>> print(np.dot(M, vec))
[0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
```

```pycon
>>> # after that, we get non zero output (in general at least)
>>> vec = [1] * 200 + [1] + [0] * (1025 - 201)
>>> print(np.dot(M, vec))
[0.01612903 0.         0.         0.         0.         0.
 0.         0.         0.         0.         0.         0.
 0.         0.         0.        ]
```

### shaded.band_projection_matrix.make_band_matrix_row(list_entries, row_len)

Makes a row for the spectral bucket matrix. The row is zero everywhere except on the entries of index in
list_entries where it is 1 / len(list_entries)

* **Parameters:**
  * **list_entries** – the indices of non zero entries of the row
  * **row_len** – the length of the row
* **Returns:**
  an array of length row_len as described above

```pycon
>>> make_band_matrix_row([3], 5)
array([0., 0., 0., 1., 0.])
>>> make_band_matrix_row([0, 3], 5)
array([0.5, 0. , 0. , 0.5, 0. ])
```

### shaded.band_projection_matrix.make_band_proj_matrix(n_buckets=15, n_freq=1025, freqs_weighting=<function <lambda>>, non_empty_bucket=True, reverse=False)

Uses make_buckets and make_band_matrix to make a band-based projection matrix

* **Parameters:**
  * **n_buckets** – final number of buckets
  * **freqs_weighting** – any function assigning a non-negative value to each
    element in the freq_range
    If given a list, the function will be assumed
    to be the one to one mapping the frequencies to the value in the list
  * **n_freq** – the number of column of the matrix
  * **non_empty_bucket** – if set to true, all buckets will have at least one element
  * **reverse** – if set to true, will start aggregating higher frequencies instead
* **Returns:**
  a len(buckets) by n_freq matrix

```pycon
>>> make_band_proj_matrix(n_buckets=3, n_freq=10)
array([[0.14285714, 0.14285714, 0.14285714, 0.14285714, 0.14285714,
        0.14285714, 0.14285714, 0.        , 0.        , 0.        ],
       [0.        , 0.        , 0.        , 0.        , 0.        ,
        0.        , 0.        , 0.33333333, 0.33333333, 0.33333333]])
```

### shaded.band_projection_matrix.make_buckets(n_buckets=15, freqs_weighting=<function <lambda>>, freq_range=(0, 1025), non_empty_bucket=True, reverse=False)

Create greedily buckets starting by aggregating lower frequencies, when the sum of
the frequencies values so far exceed the number of buckets created times the target
average value for a single bucket, a new bucket is created with or without the last
term according to which choice will be closest to the target

* **Parameters:**
  * **n_buckets** – final number of buckets
  * **freqs_weighting** – any function assigning a non-negative value to each
    element in the freq_range
    If given a list, the function will be assumed
    to be the one to one mapping the frequencies to the value in the list
  * **freq_range** – the range of frequencies considered, inclusive on both ends
  * **non_empty_bucket** – if set to true, all buckets will have at least one element
  * **reverse** – if set to true, will start aggregating higher frequencies instead, which for an increasing weight
    function will aggregate the higher frequencies into larger bins as typical
* **Returns:**
  a partition of freq_range

```pycon
>>> buckets = make_buckets(n_buckets=15, freqs_weighting=lambda x: np.log(x + 0.001), freq_range=(200, 1000))
>>> len(buckets) == 15
True
>>> buckets[0][0] # the first bucket starts at the first term of freq_range
200
>>> buckets[-1][-1] # the last bucket ends at the last term of freq_range - 1
999
```

### shaded.band_projection_matrix.make_buckets_simple(n_bucket=10, row_weights_func=<function <lambda>>, n_freq=20)

* **Parameters:**
  * **n_bucket** – int, the number of buckets to create
  * **row_weights_func** – 

    a function, non zero on the integers values from 0 to n_freq. The relative values from
    one integer a to a + 1 will become the relative number of non zero values from row a to
    row a + 1. Note that everything has to be rounded so the actual relationship is a bit more
    complex. The rounding follows two rules:
    1. at least 1 in row
    2. the excess or lack are removed from the end, one unit per index
  * **n_freq** – int, the total number of frequencies, i.e, indices in buckets
* **Returns:**
  a list of list of indices, consecutive, starting at 0 and ending at n_freq

```pycon
>>> make_buckets_simple(row_weights_func=lambda x: 1+x)
[[0], [1], [2], [3], [4, 5], [6, 7], [8, 9, 10], [11, 12, 13], [14, 15, 16], [17, 18, 19, 20]]
```

### shaded.band_projection_matrix.mel_to_hertz(mel)

convert a frequency given in mel into hertz

### shaded.band_projection_matrix.visualize_buckets(buckets, cmap='Spectral')

Makes a plot of the buckets using a heatmap

* **Parameters:**
  **buckets** – a list of the list of indices for each bucket
* **Returns:**
  a plot


# _autosummary/shaded.chained_spectral_projector.html.md

# shaded.chained_spectral_projector

Chained spectral projectors

### Functions

| [`keep_only_indices`](_autosummary/shaded.chained_spectral_projector.html.md#shaded.chained_spectral_projector.keep_only_indices)(indices[, n_freq])              | Makes a matrix which when a spectra is multiplied with it, only the entires in the list indices are kept   |
|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| [`learn_chain_proj_matrix`](_autosummary/shaded.chained_spectral_projector.html.md#shaded.chained_spectral_projector.learn_chain_proj_matrix)(X[, y, chain, ...])       | A function successively learning a projections matrix on the residue of the previous one.                  |
| [`learn_spect_proj`](_autosummary/shaded.chained_spectral_projector.html.md#shaded.chained_spectral_projector.learn_spect_proj)(X[, y, spectral_proj_name, ...]) | Function to learn each of the important spectral projection                                                |

### Classes

| [`GeneralProjectionLearner`](_autosummary/shaded.chained_spectral_projector.html.md#shaded.chained_spectral_projector.GeneralProjectionLearner)([chain, indices, ...])   |    |
|----------------------------------------------------------------------------------------------------|----|

### *class* shaded.chained_spectral_projector.GeneralProjectionLearner(chain=({'args': {'n_components': 5}, 'type': 'pca'},), indices=None, n_freq=1025)

Bases: `BaseEstimator`, `TransformerMixin`

#### fit(X, y=None, ortho=True)

Ortho set to True will make it so that the projection into the subspace will be “direction agnostic”, which
makes sense in terms of pure dimension reduction. But for some model, like lda, the length of the vectors onto
which we will project represent the relative importance of those directions. In that case it may make sense to
set ortho to False

* **Parameters:**
  * **X** – array of vectors
  * **y** – array of tags
  * **ortho** – boolean, whether or not to orthonormalize the vector onto which to project
* **Returns:**

#### set_fit_request(`*`, ortho='$UNCHANGED$')

Configure whether metadata should be requested to be passed to the `fit` method.

Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with `enable_metadata_routing=True` (see `sklearn.set_config()`).
Please check the User Guide on how the routing
mechanism works.

The options for each parameter are:

- `True`: metadata is requested, and passed to `fit` if provided. The request is ignored if metadata is not provided.
- `False`: metadata is not requested and the meta-estimator will not pass it to `fit`.
- `None`: metadata is not requested, and the meta-estimator will raise an error if the user provides it.
- `str`: metadata should be passed to the meta-estimator with this given alias instead of the original name.

The default (`sklearn.utils.metadata_routing.UNCHANGED`) retains the
existing request. This allows you to change the request for some
parameters and not others.

#### Versionadded
Added in version 1.3.

* **Parameters:**
  **ortho** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`bool`](https://docs.python.org/3/builtins/functions.html#bool), [`None`](https://docs.python.org/3/builtins/constants.html#None), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Metadata routing for `ortho` parameter in `fit`.
* **Returns:**
  **self** – The updated object.
* **Return type:**
  [`GeneralProjectionLearner`](_autosummary/shaded.chained_spectral_projector.html.md#shaded.chained_spectral_projector.GeneralProjectionLearner)

### shaded.chained_spectral_projector.keep_only_indices(indices, n_freq=1025)

Makes a matrix which when a spectra is multiplied with it, only the entires in the list indices are kept

* **Parameters:**
  * **indices** – a list of indices to keep
  * **n_freq** – the total number of frequencies in the spectra
* **Returns:**
  a matrix of size (n_freq, len(indices))

### shaded.chained_spectral_projector.learn_chain_proj_matrix(X, y=None, chain=({'args': {'n_components': 5}, 'type': 'pca'},), indices=None, n_freq=1025)

A function successively learning a projections matrix on the residue of the previous one. The projections
matrices are then concatenated and return as one single projection matrix. Note that the final projection
matrix may not produce fvs of the size the sum of the components of each part, i.e., care must be taken
to ensure each classes called must be able to produce the required number of components. For example,
if the number of classes is 10, then lda can only produce 9 dimensions. To obtain say 12 dimension, the user
will need to chain two lda’s, for example with size 9 and 3 respectively.

* **Parameters:**
  * **X** – the fvs, an array of size n\*k
  * **y** – the classes, an array of size n
  * **chain** – a tuple of dictionaries each containing the type of projection along with its parameters
  * **indices** – the indices of the spectra to work with, anything else is discarded
  * **n_freq** – the total number of entries from the spectra. Only needed if n_freq is not None, in order to
    determine the size of the freq_selection_matrix
* **Returns:**
  a single projection matrix

### shaded.chained_spectral_projector.learn_spect_proj(X, y=None, spectral_proj_name='pca', clustering_meth='KMeans', clustering_options=('KMeans', 'SpectralClustering', 'AffinityPropagation', 'AgglomerativeClustering', 'Birch', 'MeanShift'), kwargs_feat=None, kwargs_clust=None)

Function to learn each of the important spectral projection

* **Parameters:**
  * **X** – the fvs, an array of size n\*k
  * **y** – the classes, an array of size n
  * **spectral_proj_name** – a string of the name of the featurizer
  * **args** – extra argument to be passed to the featurizer class
* **Returns:**
  a matrix in the form of a numpy array


# _autosummary/shaded.linalg_utils.html.md

# shaded.linalg_utils

Linear algebra utils

### Functions

| `make_proj_matrix`(span_vectors)                                                |                                                                                                                                  |
|---------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| [`null_space`](_autosummary/shaded.linalg_utils.html.md#shaded.linalg_utils.null_space)(A[, rcond])         | Find an orthonormal matrix whose rows span the nullspace of the matrix A.                                                        |
| [`orth`](_autosummary/shaded.linalg_utils.html.md#shaded.linalg_utils.orth)(A)                        | Orthonormalize the matrix A, i.e, replace it with another matrix spanning the same subspace but:                                 |
| [`projection`](_autosummary/shaded.linalg_utils.html.md#shaded.linalg_utils.projection)(basis, vectors)     | The vectors live in a k dimensional space S and the columns of the basis are vectors of the same space spanning a subspace of S. |
| `projection_`(proj_mat, vectors)                                                |                                                                                                                                  |
| [`residue`](_autosummary/shaded.linalg_utils.html.md#shaded.linalg_utils.residue)(span_vectors, vectors) | find the residue of each of vectors after projection in basis                                                                    |

### shaded.linalg_utils.null_space(A, rcond=None)

Find an orthonormal matrix whose rows span the nullspace of the matrix A. Put another way, find a maximal
number of row vectors, each of which has a 0 dot product with all the rows of A, while those row vectors are
also normal to each other and of unit length

```pycon
>>> A = np.array([[1, 0, 0]])
>>> null_space(A)
array([[0., 1., 0.],
       [0., 0., 1.]])
```

```pycon
>>> A = np.array([[1, -2, 6, 8], [2.1, 6, 20, -3]])
>>> B = null_space(A)
```

The vectors are normal

```pycon
>>> np.sum(B ** 2, axis=1)
array([1., 1.])
```

### shaded.linalg_utils.orth(A)

Orthonormalize the matrix A, i.e, replace it with another matrix spanning the same subspace but:

1. with minimal number of rows
2. rows normal to each other
3. rows of length 1

* **Parameters:**
  **A** – a n-by-k array
* **Returns:**
  a n-by-k array whose row spans the same space as the rows of A and with the normal rows

```pycon
>>> M = np.array([[1,2,3], [3,4,5]])
>>> OM = orth(M)
>>> # checking the product of O and its transpose is the identity
>>> np.allclose(np.dot(OM, OM.T), np.eye(2))
True
```

### shaded.linalg_utils.projection(basis, vectors)

The vectors live in a k dimensional space S and the columns of the basis are vectors of the same
space spanning a subspace of S. Gives a representation of the projection of vector into the space
spanned by basis in term of the basis.

* **Parameters:**
  * **basis** – an n-by-k array, a matrix whose vertical columns are the vectors of the basis
  * **vectors** – an m-by-k array, a vector to be represented in the basis
* **Returns:**
  an m-by-k array

### shaded.linalg_utils.residue(span_vectors, vectors)

find the residue of each of vectors after projection in basis

* **Parameters:**
  * **span_vectors** – an n-by-k array, spanning a vector space A
  * **vectors** – an n-by-l array
* **Returns:**
  an n-by-l array, the residues of vectors with the respect of the projection in the space spanned
  by span_vectors

```pycon
>>> span_vectors = np.array([[1, 0], [0, 1]])
>>> vectors = np.array([[2, 3]])
>>> print(residue(span_vectors, vectors))
[[0 0]]
>>> span_vectors = np.array([[1, 0],[0, 0]])
>>> vectors = np.array([[2, 3]])
>>> print(residue(span_vectors, vectors))
[[0 3]]
```


# _autosummary/shaded.pair_wise_lda.html.md

# shaded.pair_wise_lda

Pairwise LDA

### Classes

| [`PairwiseLda`](_autosummary/shaded.pair_wise_lda.html.md#shaded.pair_wise_lda.PairwiseLda)([n_components])   | A class finding the hyperplane spanning the lines found by LDA when trying to separate the pair of classes   |
|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|

### *class* shaded.pair_wise_lda.PairwiseLda(n_components=None)

Bases: `BaseEstimator`, `TransformerMixin`

A class finding the hyperplane spanning the lines found by LDA when trying to
separate the pair of classes

* **Parameters:**
  **n_components** – how many pairs to keep, the first ones in the order of the
  classes (by default, all)

```pycon
>>> from sklearn.datasets import load_iris
>>> X, y = load_iris(return_X_y=True)  # 4 features, and 3 classes so 3 pairs
>>> for n_components in (None, 2):
...     plda = PairwiseLda(n_components=n_components)
...     plda.fit(X, y)
...     print(plda.transform(X).shape)
(150, 3)
(150, 2)
```

#### set_fit_request(`*`, classes='$UNCHANGED$', normal='$UNCHANGED$')

Configure whether metadata should be requested to be passed to the `fit` method.

Note that this method is only relevant when this estimator is used as a
sub-estimator within a meta-estimator and metadata routing is enabled
with `enable_metadata_routing=True` (see `sklearn.set_config()`).
Please check the User Guide on how the routing
mechanism works.

The options for each parameter are:

- `True`: metadata is requested, and passed to `fit` if provided. The request is ignored if metadata is not provided.
- `False`: metadata is not requested and the meta-estimator will not pass it to `fit`.
- `None`: metadata is not requested, and the meta-estimator will raise an error if the user provides it.
- `str`: metadata should be passed to the meta-estimator with this given alias instead of the original name.

The default (`sklearn.utils.metadata_routing.UNCHANGED`) retains the
existing request. This allows you to change the request for some
parameters and not others.

#### Versionadded
Added in version 1.3.

* **Parameters:**
  * **classes** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`bool`](https://docs.python.org/3/builtins/functions.html#bool), [`None`](https://docs.python.org/3/builtins/constants.html#None), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Metadata routing for `classes` parameter in `fit`.
  * **normal** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`bool`](https://docs.python.org/3/builtins/functions.html#bool), [`None`](https://docs.python.org/3/builtins/constants.html#None), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Metadata routing for `normal` parameter in `fit`.
* **Returns:**
  **self** – The updated object.
* **Return type:**
  [`PairwiseLda`](_autosummary/shaded.pair_wise_lda.html.md#shaded.pair_wise_lda.PairwiseLda)


# _autosummary/shaded.pseudo_lda.html.md

# shaded.pseudo_lda

Pseudo LDA

### Classes

| [`PseudoLda`](_autosummary/shaded.pseudo_lda.html.md#shaded.pseudo_lda.PseudoLda)(n_components)   | A class finding the hyperplane passing the centers of the classes in y and projecting the vectors in X onto that hyperplane.   |
|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|

### *class* shaded.pseudo_lda.PseudoLda(n_components)

Bases: `BaseEstimator`, `TransformerMixin`

A class finding the hyperplane passing the centers of the classes in y and projecting the vectors in X
onto that hyperplane. The number of components is fixed to n_classes - 1, no more no less. If the classes form
well separated spherical clusters, the class will work as well as LDA but be much faster.
Trouble will arise if the clusters are parallel ellipsoides, close enough that there centers will be relatively
close in the hyperplane chosen by PseudoLda.


# _autosummary/shaded.pseudo_pca.html.md

# shaded.pseudo_pca

Pseudo PCA

### Classes

| [`PseudoPca`](_autosummary/shaded.pseudo_pca.html.md#shaded.pseudo_pca.PseudoPca)(n_components[, n_samples])   | A class imitating PCA in the following way:   |
|-----------------------------------------------------------------------------------------|-----------------------------------------------|

### *class* shaded.pseudo_pca.PseudoPca(n_components, n_samples=None)

Bases: `BaseEstimator`, `TransformerMixin`

A class imitating PCA in the following way:


# _autosummary/shaded.util.html.md

# shaded.util

Util


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-28 06:12 UTC** from commit ce39230 on branch master, for **shaded 0.1.9** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.9) is behind the latest release on PyPI (0.1.10): `pip install shaded` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | ce392302b0375bd19bbc64f38835039ff88cbb68 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/shaded         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/shaded                                                                 |
| Run          | 52237188344                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | ce392302b0375bd19bbc64f38835039ff88cbb68 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #933331                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.10, newer than the documented version (0.1.9).

## Reproduce

```bash
git clone https://github.com/i2mint/shaded && cd shaded
git checkout ce392302b0375bd19bbc64f38835039ff88cbb68
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


