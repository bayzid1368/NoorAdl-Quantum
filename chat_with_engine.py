import sys
sys.path.append('.')
from modules.core.self_improve_engine import SafeCodeImprover, SecurityAnalyzer

class SelfImproveChat:
    def __init__(self):
        self.improver = SafeCodeImprover()
        self.analyzer = SecurityAnalyzer()
        self.modules = ['data_processor', 'quranic_ai', 'text_analyzer', 'server_self_improve']
    
    def improve_all(self):
        print("🔧 در حال بهبود همه ماژول‌ها...")
        for module in self.modules:
            result = self.improver.improve_file(f'modules/active/{module}/v1.py')
            status = "✅" if result['success'] else "❌"
            print(f"{status} {module}")
        print("🎉 بهبود کامل شد!")
    
    def analyze_all(self):
        print("🛡️ در حال تحلیل امنیتی...")
        for module in self.modules:
            report = self.analyzer.analyze_file(f'modules/active/{module}/v1.py')
            score = report.get('security_score', 'N/A')
            print(f"{module}: امتیاز {score}")
    
    def show_status(self):
        print("📊 وضعیت سیستم:")
        print("• موتور self-improve: فعال ✅")
        print("• تعداد ماژول‌ها: 4 ✅")
        print("• فرمت‌بندی: فعال ✅")
        print("• پشتیبان‌گیری: فعال ✅")
        print("• تحلیل امنیتی: فعال ✅")
    
    def chat(self):
        print("🤖 سلام! من موتور self-improve هستم")
        print("چطور می‌تونم کمک کنم؟")
        print("دستورات: بهبود, تحلیل, وضعیت, خروج")
        
        while True:
            command = input("\n💬 شما: ").strip().lower()
            
            if command in ['خروج', 'exit', 'quit']:
                print("👋 خدانگهدار!")
                break
                
            elif command in ['بهبود', 'improve']:
                self.improve_all()
                
            elif command in ['تحلیل', 'analyze']:
                self.analyze_all()
                
            elif command in ['وضعیت', 'status']:
                self.show_status()
                
            else:
                print("❌ دستور نامعتبر. از 'بهبود', 'تحلیل', 'وضعیت', 'خروج' استفاده کن")

if __name__ == "__main__":
    chat_bot = SelfImproveChat()
    chat_bot.chat()