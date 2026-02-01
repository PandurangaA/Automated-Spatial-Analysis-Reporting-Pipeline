import geopandas as gpd

def load_layer(path):
    return gpd.read_file(path)
