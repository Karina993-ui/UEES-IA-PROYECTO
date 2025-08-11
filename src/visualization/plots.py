import matplotlib.pyplot as plt

def plot_series(df, x, y):
    plt.figure()
    plt.plot(df[x], df[y])
    plt.title(f"{y} vs {x}")
    plt.xlabel(x); plt.ylabel(y)
    return plt.gcf()
