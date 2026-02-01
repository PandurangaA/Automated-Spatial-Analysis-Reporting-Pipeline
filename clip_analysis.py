import geopandas as gpd

def clip_layer(target_gdf, clip_gdf):
    return gpd.clip(target_gdf, clip_gdf)
