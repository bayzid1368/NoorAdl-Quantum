# fix_modules.py
import json
from pathlib import Path

def fix_modules():
    modules_dir = Path("modules/active")
    
    # text_analyzer
    text_dir = modules_dir / "text_analyzer"
    text_code = '''
"""
آنالایزر متن - ایجاد شده توسط NoorAdl
"""
import json

def analyze_text(text: str) -> dict:
    """تحلیل متن و استخراج ویژگی‌ها"""
    words = text.split()
    return {
        "word_count": len(words),
        "character_count": len(text),
        "language": "persian"
    }

def main():
    sample_text = "این یک متن نمونه است"
    result = analyze_text(sample_text)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
'''
    (text_dir / "v1.py").write_text(text_code.strip(), encoding="utf-8")
    
    metadata = {
        "name": "text_analyzer", 
        "version": 1,
        "created": "2024-01-01T00:00:00Z"
    }
    (text_dir / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    print("✅ text_analyzer/v1.py ایجاد شد")

    # data_processor
    data_dir = modules_dir / "data_processor"
    data_code = '''
def process_data(data):
    """پردازش داده‌ها"""
    return {"processed": True, "items": len(data)}
'''
    (data_dir / "v1.py").write_text(data_code.strip(), encoding="utf-8")
    (data_dir / "metadata.json").write_text(json.dumps({"name": "data_processor", "version": 1}, indent=2), encoding="utf-8")
    print("✅ data_processor/v1.py ایجاد شد")

    # sample
    sample_dir = modules_dir / "sample" 
    sample_code = '''
def hello():
    return "Hello World"
'''
    (sample_dir / "v1.py").write_text(sample_code.strip(), encoding="utf-8")
    (sample_dir / "metadata.json").write_text(json.dumps({"name": "sample", "version": 1}, indent=2), encoding="utf-8")
    print("✅ sample/v1.py ایجاد شد")

if __name__ == "__main__":
    fix_modules()