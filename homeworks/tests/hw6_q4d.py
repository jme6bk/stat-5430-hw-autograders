OK_FORMAT = True

test = {
    "name": "hw6_q4d",
    "points": 2,
    "suites": [
        {
            "cases": [
                {
                    # First four columns renamed, in order
                    "code": r"""
                    >>> list(iris_with_short_names.columns[:4]) == ["s_len", "s_wid", "p_len", "p_wid"]
                    True
                    """,
                    "hidden": False,
                },
                {
                    # A 2 x 2 figure exists and every subplot's x-label names its column
                    "code": r"""
                    >>> import matplotlib.pyplot as plt
                    >>> axes = plt.gcf().get_axes()
                    >>> len(axes) == 4
                    True
                    >>> {ax.get_xlabel() for ax in axes} == {"s_len", "s_wid", "p_len", "p_wid"}
                    True
                    >>> all(len(ax.patches) > 0 for ax in axes)
                    True
                    """,
                    "hidden": False,
                },
            ],
            "scored": True,
            "type": "doctest",
        },
    ],
}
