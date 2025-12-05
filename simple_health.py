cd C:\NoorAdl-Quantum

# ایجاد فایل simple_health.py
(
echo """
HealthChecker ساده برای جلوگیری از Circular Import
"""

echo import os
echo import time
echo from pathlib import Path
echo from datetime import datetime
echo.
echo class SimpleHealthChecker:
echo     """بررسی سلامت ساده سیستم"""
echo.
echo     def __init__(self):
echo         self.start_time = time.time()
echo         self.required_dirs = [
echo             "modules/active",
echo             "modules/versions", 
echo             "logs",
echo             "backups"
echo         ]
echo.
echo     def quick_health_check(self) -> bool:
echo         """بررسی سریع سلامت برای startup"""
echo         try:
echo             # بررسی و ایجاد پوشه‌های ضروری
echo             for dir_path in self.required_dirs:
echo                 Path(dir_path).mkdir(parents=True, exist_ok=True)
echo             return True
echo         except Exception:
echo             return False
echo.
echo     def check_system_health(self) -> dict:
echo         """بررسی سلامت کامل سیستم"""
echo         health_report = {
echo             "timestamp": datetime.utcnow().isoformat() + "Z",
echo             "system_uptime": round(time.time() - self.start_time, 2),
echo             "overall_status": "healthy",
echo             "services": {},
echo             "issues": [],
echo             "resources": {}
echo         }
echo.
echo         try:
echo             # بررسی پوشه‌ها
echo             dirs_ok = all(Path(dir_path).exists() for dir_path in self.required_dirs)
echo             health_report["services"]["filesystem"] = {
echo                 "healthy": dirs_ok,
echo                 "directories": {dir: Path(dir).exists() for dir in self.required_dirs}
echo             }
echo.
echo             if not dirs_ok:
echo                 health_report["issues"].append("Some directories missing")
echo                 health_report["overall_status"] = "degraded"
echo.
echo         except Exception as e:
echo             health_report["overall_status"] = "unhealthy"
echo             health_report["issues"].append(f"Health check failed: {e}")
echo.
echo         return health_report
echo.
echo # Singleton instance
echo health_checker = SimpleHealthChecker()
) > server/simple_health.py

# حالا تست کن
python main.py