class Config:
    """
    Simple configuration container.
    """

    def __init__(self, **kwargs):
        self._values = kwargs

    def get(self, key, default=None):
        return self._values.get(key, default)

    def set(self, key, value):
        self._values[key] = value
