# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""AI 文本润色 — 公共接口模块。"""

from .routes import router
from .service import AIPolishError, polish_text

__all__ = ["AIPolishError", "polish_text", "router"]
