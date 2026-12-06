import time
import numpy as np


def multiply_with_loop(arr: np.ndarray, factor: float) -> np.ndarray:
    """
    Return a new array where every element of `arr` is multiplied
    by `factor`, computed using an explicit Python for loop
    (not vectorized). This exists to be timed against the
    vectorized version below.
    """
    result = np.empty_like(arr)
    for i in range(len(arr)):
        result[i] = arr[i] * factor
    return result


def multiply_vectorized(arr: np.ndarray, factor: float) -> np.ndarray:
    """
    Return a new array where every element of `arr` is multiplied
    by `factor`, using a single vectorized expression
    (arr * factor).
    """
    return arr * factor


def time_both_approaches(arr: np.ndarray, factor: float) -> dict:
    """
    Time both multiply_with_loop and multiply_vectorized on the
    same `arr` and `factor`, using time.time() (or time.perf_counter)
    before and after each call.

    Return a dictionary:
      {
        "loop_result": <result of multiply_with_loop>,
        "vectorized_result": <result of multiply_vectorized>,
        "loop_time_seconds": <float>,
        "vectorized_time_seconds": <float>,
        "vectorized_was_faster": <True if vectorized_time_seconds
            < loop_time_seconds>
      }
    """
    t1 = time.time()
    loop_result = multiply_with_loop(arr, factor)
    t2 = time.time()
    loop_time_seconds = t2 - t1
    t1 = time.time()
    vec_result = multiply_vectorized(arr, factor)
    t2 = time.time()
    vectorized_time_seconds = t2 - t1
    print(loop_time_seconds, vectorized_time_seconds)
    return {
        "loop_result": loop_result,
        "vectorized_result": vec_result,
        "loop_time_seconds": loop_time_seconds,
        "vectorized_time_seconds": vectorized_time_seconds,
        "vectorized_was_faster": vectorized_time_seconds < loop_time_seconds
    }
