"""Small numerical assertions shared by independent model checks."""
import numpy as np

def close(a,b,tol=1e-10):
    error=float(np.max(abs(np.asarray(a)-np.asarray(b))))
    assert error<tol,(error,a,b)
    return error


def ground(h):return float(np.linalg.eigvalsh(h.toarray() if hasattr(h,'toarray') else h)[0])
