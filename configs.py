# ==============================================================================
# 全局配置参数
# ==============================================================================

class MapConfig:
    """地图初始化配置"""
    init_center: dict = {"lng": 0, "lat": 0}
    init_zoom: int = 5


class PanelConfig:
    """参数面板组件配置"""
    # 网格滑块参数配置
    grid_slider_max: int =30
    # 自动生成marks: 包含 1 和 能被 5 整除的数，直到最大值
    grid_slider_marks: list = [1] + [i for i in range(5, grid_slider_max + 1, 5)]
