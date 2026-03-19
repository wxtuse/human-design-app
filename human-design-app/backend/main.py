from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import os
from dotenv import load_dotenv
from supabase import create_client, Client

from calculator import calculate_human_design
from city_timezone import find_city
from interpretations import (
    get_type_interpretation,
    get_authority_interpretation,
    get_profile_interpretation,
    get_definition_interpretation
)

load_dotenv()

app = FastAPI(title="Human Design API", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Supabase客户端
supabase: Client = None
if os.getenv("SUPABASE_URL") and os.getenv("SUPABASE_KEY"):
    supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

# 数据模型
class CalculateRequest(BaseModel):
    name: str
    gender: str
    birth_year: int
    birth_month: int
    birth_day: int
    birth_hour: int
    birth_minute: int
    birth_city: str
    time_unknown: bool = False

class CalculateResponse(BaseModel):
    name: str
    type: str
    authority: str
    profile: str
    definition: str
    defined_centers: List[str]
    active_channels: List[tuple]
    conscious_gates: List[int]
    unconscious_gates: List[int]
    type_interpretation: dict
    authority_interpretation: dict
    profile_interpretation: dict
    definition_interpretation: str

@app.get("/health")
def health_check():
    return {"status": "ok", "timestamp": datetime.now().isoformat()}

@app.get("/api/cities")
def get_cities(query: Optional[str] = None):
    """获取城市列表，支持搜索"""
    from city_timezone import CITIES
    
    cities = []
    for name, info in CITIES.items():
        if query is None or query.lower() in name.lower():
            cities.append({
                "name": name,
                "province": info.get("province", ""),
                "lat": info["lat"],
                "lng": info["lng"]
            })
    
    return {"cities": cities[:50]}  # 限制返回数量

@app.post("/api/calculate")
def calculate(request: CalculateRequest):
    """计算人类图"""
    # 查找城市
    city_info = find_city(request.birth_city)
    if not city_info:
        raise HTTPException(status_code=400, detail=f"找不到城市: {request.birth_city}")
    
    # 如果时间不确定，默认使用12:00
    hour = request.birth_hour
    minute = request.birth_minute
    if request.time_unknown:
        hour = 12
        minute = 0
    
    try:
        # 计算人类图
        result = calculate_human_design(
            request.birth_year,
            request.birth_month,
            request.birth_day,
            hour,
            minute,
            city_info["lat"],
            city_info["lng"]
        )
        
        # 获取解读
        type_interp = get_type_interpretation(result["type"])
        authority_interp = get_authority_interpretation(result["authority"])
        profile_interp = get_profile_interpretation(result["profile"])
        definition_interp = get_definition_interpretation(result["definition"])
        
        # 保存到数据库
        if supabase:
            try:
                supabase.table("readings").insert({
                    "name": request.name,
                    "gender": request.gender,
                    "birth_date": f"{request.birth_year}-{request.birth_month:02d}-{request.birth_day:02d}",
                    "birth_time": f"{hour:02d}:{minute:02d}",
                    "birth_city": request.birth_city,
                    "birth_lat": city_info["lat"],
                    "birth_lng": city_info["lng"],
                    "type": result["type"],
                    "authority": result["authority"],
                    "profile": result["profile"],
                    "definition": result["definition"],
                    "defined_centers": result["defined_centers"],
                    "active_channels": [f"{c[0]}-{c[1]}" for c in result["active_channels"]],
                    "conscious_gates": result["conscious_gates"],
                    "unconscious_gates": result["unconscious_gates"],
                }).execute()
            except Exception as e:
                print(f"Database error: {e}")
        
        return {
            "name": request.name,
            "type": result["type"],
            "authority": result["authority"],
            "profile": result["profile"],
            "definition": result["definition"],
            "defined_centers": result["defined_centers"],
            "active_channels": result["active_channels"],
            "conscious_gates": result["conscious_gates"],
            "unconscious_gates": result["unconscious_gates"],
            "type_interpretation": type_interp,
            "authority_interpretation": authority_interp,
            "profile_interpretation": profile_interp,
            "definition_interpretation": definition_interp,
            "time_unknown": request.time_unknown,
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"计算错误: {str(e)}")

@app.get("/api/records")
def get_records(password: str, limit: int = 100):
    """获取所有记录（需要密码）"""
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123")
    if password != admin_password:
        raise HTTPException(status_code=401, detail="密码错误")
    
    if not supabase:
        raise HTTPException(status_code=500, detail="数据库未配置")
    
    try:
        response = supabase.table("readings").select("*").order("created_at", desc=True).limit(limit).execute()
        return {"records": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"数据库错误: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
