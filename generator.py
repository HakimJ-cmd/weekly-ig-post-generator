import os
import json

# System & User Prompt Configuration for Rumah123 IG Post Generator
SYSTEM_PROMPT = """
You are an expert Social Media Strategist for Rumah123 (99 Group).
Your task is to generate engaging, informative, and relatable Instagram post copy
tailored for Millennials and Gen Z (ages 22-35) who are first-time homebuyers.
"""

USER_PROMPT = """
Topic: KPR Basics & Financial Planning for First-Time Homebuyers
Target Audience: Indonesian Young Professionals
Brand: Rumah123
"""

def generate_instagram_post():
    """
    Simulates the automated pipeline fetching property insights 
    and outputting structured Instagram post content.
    """
    post_output = {
        "status": "success",
        "platform": "Instagram",
        "brand": "Rumah123",
        "content": {
            "headline": "🏠 Milenial & Gen Z Mau Beli Rumah Pertama? Jangan Asal Ambil KPR!",
            "points": [
                "1. Batas Maksimal Angsuran 30% dari Penghasilan",
                "2. Siapkan Dana Darurat dan Biaya Ekstra KPR (5-10%)",
                "3. Pahami Suku Bunga Fixed vs Floating Rate"
            ],
            "cta": "Cari pilihan hunian terbaik dan simulasi KPR di Rumah123!",
            "hashtags": ["#Rumah123", "#TipsKPR", "#PropertiIndonesia", "#MilenialPunyaRumah"]
        }
    }
    return post_output

if __name__ == "__main__":
    result = generate_instagram_post()
    print(json.dumps(result, indent=2, ensure_ascii=False))

