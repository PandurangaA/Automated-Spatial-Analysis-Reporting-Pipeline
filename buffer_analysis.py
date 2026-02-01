def create_buffer(gdf, distance):
    return gdf.copy().assign(geometry=gdf.geometry.buffer(distance))
