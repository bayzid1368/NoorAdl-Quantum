# create_server_improver.py
from pathlib import Path
import json

def create_server_improver():
    module_dir = Path("modules/active/server_self_improve")
    module_dir.mkdir(parents=True, exist_ok=True)
    
    code = '''
"""
سیستم خود-بهبودی سرور NoorAdl-Quantum
سرور می‌تواند خودش را تحلیل و بهبود دهد
"""

class ServerSelfImprover:
    """کلاس اصلی برای خود-بهبودی سرور"""
    
    def __init__(self):
        self.server_files = [
            "server/server_core.py",
            "server/api.py",
            "main.py"
        ]
        self.improvement_history = []
    
    def analyze_server_health(self) -> dict:
        """آنالیز سلامت کلی سرور"""
        analysis = {
            "server_files": {},
            "total_lines": 0,
            "total_functions": 0,
            "security_issues": [],
            "performance_opportunities": [],
            "overall_health": "good"
        }
        
        for file_path in self.server_files:
            file_analysis = self._analyze_server_file(file_path)
            analysis["server_files"][file_path] = file_analysis
            analysis["total_lines"] += file_analysis.get("lines", 0)
            analysis["total_functions"] += file_analysis.get("functions", 0)
            
            # جمع‌آوری مسائل امنیتی
            analysis["security_issues"].extend(file_analysis.get("security_warnings", []))
            
            # جمع‌آوری فرصت‌های بهبود
            analysis["performance_opportunities"].extend(file_analysis.get("improvement_suggestions", []))
        
        # ارزیابی کلی سلامت
        if analysis["security_issues"]:
            analysis["overall_health"] = "needs_attention"
        elif analysis["performance_opportunities"]:
            analysis["overall_health"] = "good"
        else:
            analysis["overall_health"] = "excellent"
        
        return analysis
    
    def _analyze_server_file(self, file_path: str) -> dict:
        """آنالیز یک فایل خاص از سرور"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            analysis = {
                "exists": True,
                "size_bytes": len(content),
                "lines": content.count('\\n'),
                "functions": content.count('def '),
                "classes": content.count('class '),
                "async_functions": content.count('async def'),
                "security_warnings": self._check_security_issues(content),
                "improvement_suggestions": self._suggest_improvements(content)
            }
            
            return analysis
            
        except FileNotFoundError:
            return {"exists": False, "error": "File not found"}
        except Exception as e:
            return {"exists": False, "error": str(e)}
    
    def _check_security_issues(self, code: str) -> list:
        """بررسی مسائل امنیتی در کد"""
        security_issues = []
        
        dangerous_patterns = {
            "eval(": "استفاده از eval خطرناک است",
            "exec(": "استفاده از exec خطرناک است", 
            "os.system": "اجرای دستورات سیستم خطرناک است",
            "subprocess.run": "اجرای فرآیندهای خارجی نیاز به بررسی دارد",
            "__import__": "import پویا ممکن است خطرناک باشد",
            "pickle.loads": "بارگذاری pickle خطر امنیتی دارد"
        }
        
        for pattern, description in dangerous_patterns.items():
            if pattern in code:
                security_issues.append(f"{pattern}: {description}")
        
        return security_issues
    
    def _suggest_improvements(self, code: str) -> list:
        """پیشنهاد بهبودهای عملکردی"""
        suggestions = []
        
        # بررسی توابع async بدون await
        if "async def" in code:
            async_funcs = code.count('async def')
            await_count = code.count('await ')
            if async_funcs > await_count:
                suggestions.append("بررسی توابع async که ممکن است await ندارند")
        
        # بررسی فایل‌های بسیار بزرگ
        lines = code.count('\\n')
        if lines > 300:
            suggestions.append(f"فایل بزرگ ({lines} خط) -可以考虑 تقسیم به ماژول‌های کوچک‌تر")
        
        # بررسی TODO/FIXME
        if "TODO" in code or "FIXME" in code:
            suggestions.append("کد حاوی TODO/FIXME - نیاز به تکمیل دارد")
        
        # بررسی خطوط خالی زیاد
        empty_lines = code.count('\\n\\n')
        if empty_lines > lines * 0.3:  # بیش از 30% خطوط خالی
            suggestions.append("خطوط خالی زیاد -可以考虑 بهینه‌سازی فرمت")
        
        return suggestions
    
    def generate_improvement_report(self) -> dict:
        """تولید گزارش کامل بهبود"""
        health_analysis = self.analyze_server_health()
        
        report = {
            "timestamp": "2024-01-01T00:00:00Z",
            "server_health": health_analysis["overall_health"],
            "files_analyzed": len(health_analysis["server_files"]),
            "total_code_lines": health_analysis["total_lines"],
            "total_functions": health_analysis["total_functions"],
            "critical_issues": {
                "security_issues": health_analysis["security_issues"],
                "count_security_issues": len(health_analysis["security_issues"])
            },
            "improvement_opportunities": {
                "suggestions": health_analysis["performance_opportunities"],
                "count_suggestions": len(health_analysis["performance_opportunities"])
            },
            "recommended_actions": self._generate_action_plan(health_analysis)
        }
        
        # ذخیره در تاریخچه
        self.improvement_history.append(report)
        
        return report
    
    def _generate_action_plan(self, analysis: dict) -> list:
        """تولید طرح اقدام برای بهبود"""
        actions = []
        
        # اقدامات امنیتی
        if analysis["security_issues"]:
            actions.append("اولویت: رفع مسائل امنیتی")
            for issue in analysis["security_issues"][:3]:  # 3 مورد اول
                actions.append(f"  - بررسی: {issue}")
        
        # اقدامات بهبود عملکرد
        if analysis["performance_opportunities"]:
            actions.append("بهبود عملکرد و ساختار")
            for suggestion in analysis["performance_opportunities"][:3]:
                actions.append(f"  - {suggestion}")
        
        # اقدامات عمومی
        actions.append("بررسی منظم سلامت سرور")
        actions.append("آپدیت مستمر ماژول‌های امنیتی")
        
        return actions
    
    def get_improvement_history(self) -> list:
        """دریافت تاریخچه بهبودها"""
        return self.improvement_history

# تست و نمایش عملکرد
if __name__ == "__main__":
    print("🧠 سیستم خود-بهبودی سرور NoorAdl-Quantum")
    print("=" * 50)
    
    improver = ServerSelfImprover()
    
    # آنالیز سلامت
    health_report = improver.analyze_server_health()
    print(f"📊 سلامت کلی سرور: {health_report['overall_health']}")
    print(f"📁 فایل‌های آنالیز شده: {len(health_report['server_files'])}")
    print(f"📝 خطوط کد کل: {health_report['total_lines']}")
    print(f"🔧 توابع: {health_report['total_functions']}")
    
    # گزارش بهبود
    improvement_report = improver.generate_improvement_report()
    print(f"⚠️  مسائل امنیتی: {improvement_report['critical_issues']['count_security_issues']}")
    print(f"💡 پیشنهادهای بهبود: {improvement_report['improvement_opportunities']['count_suggestions']}")
    
    print("\\n🎯 اقدامات پیشنهادی:")
    for action in improvement_report['recommended_actions']:
        print(f"  • {action}")
    
    print("\\n🚀 برای بهبود خودکار این ماژول، برو به:")
    print("   http://localhost:8000/api/improve/server_self_improve")
'''
    
    (module_dir / "v1.py").write_text(code.strip(), encoding="utf-8")
    
    metadata = {
        "name": "server_self_improve",
        "version": 1,
        "description": "سیستم خود-بهبودی سرور NoorAdl-Quantum",
        "category": "server_maintenance",
        "capabilities": [
            "آنالیز سلامت سرور",
            "شناسایی مسائل امنیتی", 
            "پیشنهاد بهبودهای عملکردی",
            "تولید گزارش خودکار"
        ]
    }
    
    (module_dir / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    
    print("✅ ماژول خود-بهبودی سرور ایجاد شد!")
    print("🌐 برای بهبود خودکار برو به: http://localhost:8000/api/improve/server_self_improve")
    print("📊 این ماژول می‌تواند سرور را تحلیل کرده و خودش را بهبود دهد!")

if __name__ == "__main__":
    create_server_improver()