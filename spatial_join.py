import geopandas as gpd

def perform_spatial_join(left_gdf, right_gdf, how="inner"):
    return gpd.sjoin(left_gdf, right_gdf, how=how)
