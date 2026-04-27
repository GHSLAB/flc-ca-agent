from .grid_callbacks import register_grid_callbacks
from .map_callbacks import register_map_callbacks
from .simulation_callbacks import register_simulation_callbacks
from .panel_callbacks import register_panel_callbacks

def register_all_callbacks(app):
    """注册所有回调"""
    register_map_callbacks(app)
    register_grid_callbacks(app)
    register_simulation_callbacks(app)
    register_panel_callbacks(app)