from .map_callbacks import register_map_callbacks
from .grid_callbacks import register_grid_callbacks

def register_all_callbacks(app):
    register_map_callbacks(app)
    register_grid_callbacks(app)