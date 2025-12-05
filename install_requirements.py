# install_requirements.py
"""
نصب خودکار کتابخانه‌های مورد نیاز NoorAdl-Quantum
"""

import subprocess
import sys
import importlib
import os

def install_package(package):
    """نصب یک کتابخانه"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} نصب شد")
        return True
    except Exception as e:
        print(f"❌ خطا در نصب {package}: {e}")
        return False

def check_and_install_requirements():
    """بررسی و نصب کتابخانه‌های مورد نیاز"""
    
    requirements = [
        "psutil",           # مانیتورینگ سیستم
        "networkx",         # گراف‌های معنایی  
        "fastapi",          # سرور وب
        "uvicorn",          # اجرای سرور
        "websockets",       # WebSocket
        "pydantic",         # validation
        "numpy",           # محاسبات علمی
        "setuptools",      # مدیریت پکیج‌ها
        "requests",        # درخواست‌های HTTP
        "aiofiles",        # فایل‌های async
        "python-multipart" # آپلود فایل
    ]
    
    print("🔍 بررسی کتابخانه‌های مورد نیاز...")
    
    installed_count = 0
    for package in requirements:
        try:
            importlib.import_module(package)
            print(f"✅ {package} از قبل نصب است")
        except ImportError:
            print(f"📦 در حال نصب {package}...")
            if install_package(package):
                installed_count += 1
    
    print(f"\n🎯 نصب {installed_count} کتابخانه جدید کامل شد")
    
    # ایجاد فایل requirements.txt
    with open("requirements.txt", "w", encoding="utf-8") as f:
        for package in requirements:
            f.write(f"{package}\n")
    
    return installed_count

if __name__ == "__main__":
    print("🚀 NoorAdl-Quantum - نصب خودکار کتابخانه‌ها")
    print("📍 مسیر: C:\\NoorAdl-Quantum")
    print("=" * 50)
    
    installed = check_and_install_requirements()
    
    if installed > 0:
        print(f"\n🎉 {installed} کتابخانه با موفقیت نصب شدند!")
    else:
        print("\n✅ تمام کتابخانه‌ها از قبل نصب هستند!")
    
    print("\n📝 برای اجرای سیستم دستور زیر را وارد کنید:")
    print("   python main.py")