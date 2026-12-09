def load_data(fpath: str) -> str:
    """
    Loads data from the passed file.
    """
    data = ""
    with open(fpath, 'r') as f:
        data = f.read()
    return data