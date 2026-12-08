# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""数据适配器模块 — 将不同数据源类型统一转换为 OHLCV 格式。"""

from .base_adapter import AdapterResult, BaseDataAdapter, LoadConfig
from .factory import DataAdapterFactory

__all__ = [
    "AdapterResult",
    "BaseDataAdapter",
    "DataAdapterFactory",
    "LoadConfig",
]
