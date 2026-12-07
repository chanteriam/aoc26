def load_data(fpath: str) -> str:
    """
    Loads data from the passed file.
    """
    data = ""
    with open(fpath, 'r') as f:
        data = f.read()
    return data

def ceildiv(a, b):
    """
    Ceiling divisoin, from 
    https://stackoverflow.com/questions/14822184/is-there-a-ceiling-equivalent-of-operator-in-python.
    """
    return -(a // -b)
