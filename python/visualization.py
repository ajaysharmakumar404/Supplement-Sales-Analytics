import matplotlib.pyplot as plt
import numpy as np


def line_plot(data, title, xlabel, ylabel, figsize=(10, 5)):
    plt.figure(figsize=figsize)

    plt.plot(
        data.index,
        data.values,
        marker="o",
        linewidth=2
    )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.xticks(rotation=45)
    plt.grid(True)

    plt.tight_layout()
    plt.show()


def bar_plot(data, title, xlabel, ylabel, figsize=(10, 5)):
    plt.figure(figsize=figsize)

    data.plot(kind="bar")

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()


def horizontal_bar_plot(data, title, xlabel, ylabel, figsize=(10, 6)):
    plt.figure(figsize=figsize)

    data.plot(kind="barh")

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.tight_layout()
    plt.show()


def histogram(data, column, bins=20, figsize=(8, 5)):
    plt.figure(figsize=figsize)

    plt.hist(data[column], bins=bins)

    plt.title(f"Distribution of {column}")
    plt.xlabel(column)
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()


def scatter_plot(data, x, y, figsize=(8, 5)):
    plt.figure(figsize=figsize)

    plt.scatter(data[x], data[y])

    plt.title(f"{y} vs {x}")
    plt.xlabel(x)
    plt.ylabel(y)

    plt.tight_layout()
    plt.show()


def correlation_heatmap(corr_matrix, figsize=(10, 8)):
    plt.figure(figsize=figsize)

    plt.imshow(corr_matrix, interpolation="nearest")

    plt.colorbar()

    plt.xticks(
        range(len(corr_matrix.columns)),
        corr_matrix.columns,
        rotation=90
    )

    plt.yticks(
        range(len(corr_matrix.columns)),
        corr_matrix.columns
    )

    plt.title("Correlation Matrix")

    plt.tight_layout()
    plt.show()


def pie_chart(data, title, figsize=(8, 8)):
    plt.figure(figsize=figsize)

    plt.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(title)

    plt.tight_layout()
    plt.show()