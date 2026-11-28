"""Two modules that import each other can fail half-way."""
try:
    import loop.rules
except ImportError as err:
    print(type(err).__name__)
    print("partially initialized" in str(err))
    print("circular import" in str(err))
