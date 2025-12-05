#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from datetime import datetime
import requests
import json

app = FastAPI(
    title="نورعادل-کوانتوم",
    version="2.0",
    description="سیستم هوش مصنوعی پیشرفته نورعادل-کوانتوم"
)

class SelfImproveRequest(BaseModel):
    action: str = "auto_improve"

class ChatRequest(BaseModel):
    message: str

class AIResponse:
    def __init__(self):
        self.knowledge_base = {
            "سلام": "سلام! به نورعادل-کوانتوم خوش آمدید. چگونه می‌توانم کمک کنم؟",
            "خداحافظ": "خداحافظ! از صحبت با شما خوشحال شدم.",
            "اسم تو چیه": "من نورعادل-کوانتوم هستم، یک هوش مصنوعی پیشرفته.",
            "چطور میتونی کمک کنی": "می‌توانم در پاسخ به سوالات، تحلیل متن، و حل مسائل ساده کمک کنم.",
            "هوش مصنوعی": "بله! من یک سیستم هوش مصنوعی هستم که با پایتون توسعه داده شده‌ام."
        }
    
    def generate_response(self, user_message: str) -> str:
        user_message = user_message.lower().strip()
        
        # جستجو در پایگاه دانش
        for key in self.knowledge_base:
            if key in user_message:
                return self.knowledge_base[key]
        
        # منطق پاسخ هوشمند
        if "چطور" in user_message and "حال" in user_message:
            return "من یک AI هستم، اما از پرسیدن حال شما خوشحالم! چطور می‌توانم کمک کنم؟"
        
        elif "ساعت" in user_message:
            current_time = datetime.now().strftime("%H:%M")
            return f"الان ساعت {current_time} است."
        
        elif "تاریخ" in user_message:
            current_date = datetime.now().strftime("%Y/%m/%d")
            return f"امروز تاریخ {current_date} است."
        
        elif "محاسبه" in user_message:
            return "می‌توانم در محاسبات ساده کمک کنم. مثلاً بپرسید: 'محاسبه کن ۲ به علاوه ۲'"
        
        elif "پایتون" in user_message or "python" in user_message:
            return "پایتون یک زبان برنامه‌نویسی عالی برای توسعه AI است!"
        
        elif "?" in user_message or "؟" in user_message:
            return "سوال خوبی پرسیدید! من سعی می‌کنم بهترین پاسخ را بدهم."
        
        else:
            return self._creative_response(user_message)
    
    def _creative_response(self, message: str) -> str:
        responses = [
            f"پیام جالب شما '{message}' را دریافت کردم. در حال پردازش هستم...",
            "سوال خوبی است! من یک AI در حال یادگیری هستم.",
            "این موضوع برای من هم جالب است. می‌توانید بیشتر توضیح دهید؟",
            "در حال تحلیل پیام شما هستم... لطفاً کمی صبر کنید.",
            "من سیستم نورعادل-کوانتوم هستم. چگونه می‌توانم به شما کمک کنم؟"
        ]
        import random
        return random.choice(responses)
    
    def learn_new_response(self, question: str, answer: str):
        """یادگیری پاسخ جدید"""
        self.knowledge_base[question.lower()] = answer
        return f"یاد گرفتم: '{question}' -> '{answer}'"

# ایجاد نمونه هوش مصنوعی
ai_engine = AIResponse()

@app.get("/")
def root():
    return {"پیام": "سیستم نورعادل-کوانتوم فعال شد", "وضعیت": "در حال اجرا"}

@app.get("/health")
def health():
    return {
        "وضعیت": "سالم", 
        "زمان": datetime.utcnow().isoformat() + "Z",
        "سرویس": "نورعادل-کوانتوم",
        "هوش_مصنوعی": "فعال"
    }

@app.post("/system/self-improve")
def self_improve(request: SelfImproveRequest):
    return {
        "موفقیت": True,
        "پیام": "سیستم خود-بهبودی فعال شد",
        "عمل": request.action,
        "زمان": datetime.utcnow().isoformat() + "Z"
    }

@app.get("/system/status")
def system_status():
    return {
        "وضعیت": "فعال",
        "نسخه": "2.0",
        "سرویس": "نورعادل-کوانتوم",
        "هوش_مصنوعی": "فعال",
        "تعداد_دانش": len(ai_engine.knowledge_base),
        "زمان": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/chat")
def chat(request: ChatRequest):
    پیام_کاربر = request.message.strip()
    
    # تولید پاسخ توسط هوش مصنوعی
    پاسخ_هوشمند = ai_engine.generate_response(پیام_کاربر)
    
    return {
        "پاسخ": پاسخ_هوشمند,
        "زمان": datetime.utcnow().isoformat() + "Z",
        "پیام_اصلی": پیام_کاربر,
        "سیستم": "نورعادل-کوانتوم",
        "مدل": "AI Engine v2.0"
    }

@app.post("/ai/learn")
def learn_ai(question: str, answer: str):
    """آموزش پاسخ جدید به هوش مصنوعی"""
    result = ai_engine.learn_new_response(question, answer)
    return {
        "موفقیت": True,
        "پیام": result,
        "تعداد_دانش": len(ai_engine.knowledge_base)
    }

@app.get("/ai/knowledge")
def get_knowledge():
    """دریافت پایگاه دانش هوش مصنوعی"""
    return {
        "تعداد_موارد": len(ai_engine.knowledge_base),
        "دانش": ai_engine.knowledge_base
    }

@app.get("/info")
def system_info():
    return {
        "نام": "نورعادل-کوانتوم",
        "نسخه": "2.0",
        "توضیحات": "سیستم هوش مصنوعی پیشرفته با قابلیت یادگیری",
        "توسعه_دهنده": "تیم نورعادل",
        "قابلیت‌ها": ["چت هوشمند", "یادگیری پویا", "پردازش زبان طبیعی"],
        "زمان": datetime.utcnow().isoformat() + "Z"
    }

if __name__ == "__main__":
    print("🚀 سرور نورعادل-کوانتوم راه‌اندازی شد")
    print("🤖 هوش مصنوعی فعال شد")
    print("📡 در حال گوش دادن روی: http://0.0.0.0:8000")
    print("📚 مستندات API: http://0.0.0.0:8000/docs")
    print("💡 endpoints جدید: /chat, /ai/learn, /ai/knowledge")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")