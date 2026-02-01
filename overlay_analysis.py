import geopandas as gpd

def perform_overlay(gdf1, gdf2, how="intersection"):
    return gpd.overlay(gdf1, gdf2, how=how)
