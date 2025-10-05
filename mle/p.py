
import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.linear_model import Perceptron as SklearnPerceptron

figdir = "../figures"

def save_fig(fname):
    if figdir:
        plt.savefig(os.path.join(figdir, fname))

np.random.seed(0)

class Perceptron(object):
    def __init__(self, no_of_inputs, max_iter=10, learning_rate=1):
        self.max_iter = max_iter
        self.learning_rate = learning_rate
        self.weights = np.zeros(no_of_inputs + 1)
        self.weights_hist = []

    def predict_single(self, inputs):
        summation = np.dot(inputs, self.weights[1:]) + self.weights[0]
        return 1 if summation > 0 else 0

    def predict(self, X):
        return np.array([self.predict_single(x) for x in X])

    def fit(self, training_inputs, labels):
        for epoch in range(self.max_iter):
            for inputs, label in zip(training_inputs, labels):
                prediction = self.predict_single(inputs)
                update = self.learning_rate * (label - prediction)
                self.weights[1:] += update * inputs
                self.weights[0] += update
                self.weights_hist.append(np.copy(self.weights))

def generateData(n):
    xb = (np.random.rand(n) * 2 - 1) / 2 - 0.5
    yb = (np.random.rand(n) * 2 - 1) / 2 + 0.5
    xr = (np.random.rand(n) * 2 - 1) / 2 + 0.5
    yr = (np.random.rand(n) * 2 - 1) / 2 - 0.5
    XB = np.stack([xb, yb], axis=1)
    XR = np.stack([xr, yr], axis=1)
    X = np.concatenate([XB, XR])
    y = np.concatenate([np.zeros(n, dtype=int), np.ones(n, dtype=int)])
    return X, y

X, y = generateData(10)

def plot_dboundary(weights, offset):
    w1, w2 = weights
    b = offset
    slope = -w1 / w2
    intercept = -b / w2
    xx = np.linspace(-1, 1, 10)
    yy = xx * slope + intercept
    plt.figure()
    colormap = np.array(["r", "k"])
    plt.scatter(X[:, 0], X[:, 1], c=colormap[y], s=40)
    plt.plot(xx, yy, "k-")
    plt.title("Decision Boundary")

def plot_dboundary_contourf(model):
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    h = 0.02
    xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                         np.arange(y_min, y_max, h))
    grid = np.c_[xx.ravel(), yy.ravel()]
    Z = model.predict(grid)
    Z = Z.reshape(xx.shape)
    plt.figure()
    plt.contourf(xx, yy, Z, alpha=0.5)
    colormap = np.array(["r", "k"])
    plt.scatter(X[:, 0], X[:, 1], c=colormap[y], s=40)
    plt.title("Decision Boundary (Contour)")

# Custom Perceptron
net = Perceptron(no_of_inputs=2)
net.fit(X, y)

w = net.weights[1:]
b = net.weights[0]
plot_dboundary(w, b)
plot_dboundary_contourf(net)

# Sklearn Perceptron
net_sklearn = SklearnPerceptron()
net_sklearn.fit(X, y)
w_sklearn = net_sklearn.coef_[0]
b_sklearn = net_sklearn.intercept_[0]

plot_dboundary(w_sklearn, b_sklearn)
plot_dboundary_contourf(net_sklearn)

plt.show()
