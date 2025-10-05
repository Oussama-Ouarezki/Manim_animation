import numpy as np


a=[2,3,4]
softmax(a)


def softmax(x):
    x_max = np.max(x, axis=-1, keepdims=True)
    e_x = np.exp(x - x_max)
    s = e_x / np.sum(e_x, axis=-1, keepdims=True)
    return np.round(s, 2)
        


