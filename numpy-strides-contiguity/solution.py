import numpy as np
import math

def compute_c_strides(shape: tuple, itemsize: int) -> tuple:
    """
    Return the strides tuple (in bytes) of a C-order array with the
    given `shape` and `itemsize`, using
        s_k = itemsize * product(shape[k+1:])
    Do not create an array to find this out.
    Example: compute_c_strides((3, 4), 8) -> (32, 8)
    """
    return tuple(itemsize * math.prod(shape[k+1:]) for k in range(len(shape)))


def byte_offset(index: tuple, strides: tuple) -> int:
    """
    Return the byte offset of the element at `index` for an array
    with the given `strides`: the sum of index[k] * strides[k].
    `index` and `strides` have the same length.
    """
    return sum(index[i] * strides[i] for i in range(len(index)))


def slice_step_strides(arr: np.ndarray, step: int) -> tuple:
    """
    Return the strides that `arr[::step]` would have (slicing along
    axis 0 only), computed from arr.strides WITHOUT performing the
    slice. `step` may be positive or negative and is never 0.
    Works for arrays of any number of dimensions (>= 1).
    """
    strides = arr.strides
    return (strides[0] * step,) + strides[1:]


def contiguity_flags(arr: np.ndarray) -> dict:
    """
    Return a dictionary with two keys:
      "c_contiguous": bool, arr.flags["C_CONTIGUOUS"]
      "f_contiguous": bool, arr.flags["F_CONTIGUOUS"]
    """
    return {
        "c_contiguous": arr.flags["C_CONTIGUOUS"],
        "f_contiguous": arr.flags["F_CONTIGUOUS"]
    }


def contiguity_of_ops(arr: np.ndarray) -> dict:
    """
    `arr` is a 2D, C-contiguous array with at least 3 rows and at
    least 3 columns.

    Return a dictionary mapping each name below to a bool: whether the
    result of that operation is C-contiguous.

      "row_slice"         -> arr[1:3]
      "column_slice"      -> arr[:, 0]
      "step_slice"        -> arr[::2]
      "transpose"         -> arr.T
      "transpose_copy"    -> arr.T.copy()
    """
    return {
        "row_slice": arr[1:3].flags["C_CONTIGUOUS"],
        "column_slice": arr[:, 0].flags["C_CONTIGUOUS"],
        "step_slice": arr[::2].flags["C_CONTIGUOUS"],
        "transpose": arr.T.flags["C_CONTIGUOUS"],
        "transpose_copy": arr.T.copy().flags["C_CONTIGUOUS"]
    }
