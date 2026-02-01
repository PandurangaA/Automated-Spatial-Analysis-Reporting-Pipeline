import pandas as pd
from analysis.data_loader import load_layer
from analysis.buffer_analysis import create_buffer
from analysis.clip_analysis import clip_layer
from analysis.spatial_join import perform_spatial_join
from analysis.overlay_analysis import perform_overlay
from utils.logger import get_logger

logger = get_logger()

def run_pipeline(roads_path, boundary_path):
    logger.info("Starting spatial analysis pipeline")

    roads = load_layer(roads_path)
    boundary = load_layer(boundary_path)

    buffered_roads = create_buffer(roads, 100)
    clipped_roads = clip_layer(buffered_roads, boundary)
    joined_data = perform_spatial_join(clipped_roads, boundary)
    overlay_result = perform_overlay(clipped_roads, boundary)

    joined_data.to_file("data/output/spatial_join.shp")
    overlay_result.to_file("data/output/overlay_result.shp")

    report = {
        "input_features": len(roads),
        "buffered_features": len(buffered_roads),
        "final_features": len(overlay_result)
    }

    pd.DataFrame([report]).to_csv("reports/analysis_report.csv", index=False)
    logger.info("Pipeline completed successfully")

if __name__ == "__main__":
    run_pipeline("data/input/roads.shp", "data/input/boundary.shp")
