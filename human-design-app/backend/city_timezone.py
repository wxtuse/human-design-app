# 城市时区数据 - 内置中国主要城市经纬度

CITIES = {
    # 直辖市
    "北京": {"lat": 39.9042, "lng": 116.4074, "province": "北京市", "timezone": "Asia/Shanghai"},
    "天津": {"lat": 39.3434, "lng": 117.3616, "province": "天津市", "timezone": "Asia/Shanghai"},
    "上海": {"lat": 31.2304, "lng": 121.4737, "province": "上海市", "timezone": "Asia/Shanghai"},
    "重庆": {"lat": 29.4316, "lng": 106.9123, "province": "重庆市", "timezone": "Asia/Shanghai"},
    
    # 省会城市
    "广州": {"lat": 23.1291, "lng": 113.2644, "province": "广东省", "timezone": "Asia/Shanghai"},
    "深圳": {"lat": 22.5431, "lng": 114.0579, "province": "广东省", "timezone": "Asia/Shanghai"},
    "杭州": {"lat": 30.2741, "lng": 120.1551, "province": "浙江省", "timezone": "Asia/Shanghai"},
    "南京": {"lat": 32.0603, "lng": 118.7969, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "武汉": {"lat": 30.5928, "lng": 114.3055, "province": "湖北省", "timezone": "Asia/Shanghai"},
    "成都": {"lat": 30.5728, "lng": 104.0668, "province": "四川省", "timezone": "Asia/Shanghai"},
    "西安": {"lat": 34.3416, "lng": 108.9398, "province": "陕西省", "timezone": "Asia/Shanghai"},
    "郑州": {"lat": 34.7466, "lng": 113.6253, "province": "河南省", "timezone": "Asia/Shanghai"},
    "长沙": {"lat": 28.2282, "lng": 112.9388, "province": "湖南省", "timezone": "Asia/Shanghai"},
    "济南": {"lat": 36.6512, "lng": 117.1205, "province": "山东省", "timezone": "Asia/Shanghai"},
    "青岛": {"lat": 36.0671, "lng": 120.3826, "province": "山东省", "timezone": "Asia/Shanghai"},
    "沈阳": {"lat": 41.8057, "lng": 123.4328, "province": "辽宁省", "timezone": "Asia/Shanghai"},
    "大连": {"lat": 38.9140, "lng": 121.6147, "province": "辽宁省", "timezone": "Asia/Shanghai"},
    "哈尔滨": {"lat": 45.8038, "lng": 126.5350, "province": "黑龙江省", "timezone": "Asia/Shanghai"},
    "长春": {"lat": 43.8171, "lng": 125.3235, "province": "吉林省", "timezone": "Asia/Shanghai"},
    "石家庄": {"lat": 38.0428, "lng": 114.5149, "province": "河北省", "timezone": "Asia/Shanghai"},
    "太原": {"lat": 37.8706, "lng": 112.5489, "province": "山西省", "timezone": "Asia/Shanghai"},
    "呼和浩特": {"lat": 40.8424, "lng": 111.7492, "province": "内蒙古", "timezone": "Asia/Shanghai"},
    "合肥": {"lat": 31.8612, "lng": 117.2830, "province": "安徽省", "timezone": "Asia/Shanghai"},
    "南昌": {"lat": 28.6829, "lng": 115.8579, "province": "江西省", "timezone": "Asia/Shanghai"},
    "福州": {"lat": 26.0745, "lng": 119.2965, "province": "福建省", "timezone": "Asia/Shanghai"},
    "厦门": {"lat": 24.4798, "lng": 118.0894, "province": "福建省", "timezone": "Asia/Shanghai"},
    "南宁": {"lat": 22.8170, "lng": 108.3665, "province": "广西", "timezone": "Asia/Shanghai"},
    "贵阳": {"lat": 26.6470, "lng": 106.6302, "province": "贵州省", "timezone": "Asia/Shanghai"},
    "昆明": {"lat": 25.0406, "lng": 102.7129, "province": "云南省", "timezone": "Asia/Shanghai"},
    "拉萨": {"lat": 29.6500, "lng": 91.1000, "province": "西藏", "timezone": "Asia/Shanghai"},
    "兰州": {"lat": 36.0611, "lng": 103.8343, "province": "甘肃省", "timezone": "Asia/Shanghai"},
    "西宁": {"lat": 36.6171, "lng": 101.7782, "province": "青海省", "timezone": "Asia/Shanghai"},
    "银川": {"lat": 38.4872, "lng": 106.2309, "province": "宁夏", "timezone": "Asia/Shanghai"},
    "乌鲁木齐": {"lat": 43.8256, "lng": 87.6168, "province": "新疆", "timezone": "Asia/Shanghai"},
    "台北": {"lat": 25.0330, "lng": 121.5654, "province": "台湾", "timezone": "Asia/Shanghai"},
    "香港": {"lat": 22.3193, "lng": 114.1694, "province": "香港", "timezone": "Asia/Hong_Kong"},
    "澳门": {"lat": 22.1987, "lng": 113.5439, "province": "澳门", "timezone": "Asia/Macau"},
    
    # 主要地级市
    "苏州": {"lat": 31.2989, "lng": 120.5853, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "无锡": {"lat": 31.4912, "lng": 120.3119, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "宁波": {"lat": 29.8683, "lng": 121.5440, "province": "浙江省", "timezone": "Asia/Shanghai"},
    "温州": {"lat": 28.0006, "lng": 120.6994, "province": "浙江省", "timezone": "Asia/Shanghai"},
    "佛山": {"lat": 23.0218, "lng": 113.1219, "province": "广东省", "timezone": "Asia/Shanghai"},
    "东莞": {"lat": 23.0430, "lng": 113.7633, "province": "广东省", "timezone": "Asia/Shanghai"},
    "珠海": {"lat": 22.2710, "lng": 113.5767, "province": "广东省", "timezone": "Asia/Shanghai"},
    "中山": {"lat": 22.5176, "lng": 113.3926, "province": "广东省", "timezone": "Asia/Shanghai"},
    "惠州": {"lat": 23.1115, "lng": 114.4158, "province": "广东省", "timezone": "Asia/Shanghai"},
    "徐州": {"lat": 34.2044, "lng": 117.2859, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "常州": {"lat": 31.8112, "lng": 119.9741, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "南通": {"lat": 31.9803, "lng": 120.8943, "province": "江苏省", "timezone": "Asia/Shanghai"},
    "烟台": {"lat": 37.4638, "lng": 121.4479, "province": "山东省", "timezone": "Asia/Shanghai"},
    "威海": {"lat": 37.5132, "lng": 122.1205, "province": "山东省", "timezone": "Asia/Shanghai"},
    "潍坊": {"lat": 36.7068, "lng": 119.1619, "province": "山东省", "timezone": "Asia/Shanghai"},
    "淄博": {"lat": 36.8130, "lng": 118.0548, "province": "山东省", "timezone": "Asia/Shanghai"},
    "临沂": {"lat": 35.1041, "lng": 118.3566, "province": "山东省", "timezone": "Asia/Shanghai"},
    "洛阳": {"lat": 34.6197, "lng": 112.4540, "province": "河南省", "timezone": "Asia/Shanghai"},
    "开封": {"lat": 34.7971, "lng": 114.3074, "province": "河南省", "timezone": "Asia/Shanghai"},
    "宜昌": {"lat": 30.6918, "lng": 111.2862, "province": "湖北省", "timezone": "Asia/Shanghai"},
    "襄阳": {"lat": 32.0091, "lng": 112.1226, "province": "湖北省", "timezone": "Asia/Shanghai"},
    "株洲": {"lat": 27.8274, "lng": 113.1340, "province": "湖南省", "timezone": "Asia/Shanghai"},
    "湘潭": {"lat": 27.8292, "lng": 112.9442, "province": "湖南省", "timezone": "Asia/Shanghai"},
    "衡阳": {"lat": 26.8934, "lng": 112.5719, "province": "湖南省", "timezone": "Asia/Shanghai"},
    "绵阳": {"lat": 31.4677, "lng": 104.6796, "province": "四川省", "timezone": "Asia/Shanghai"},
    "泸州": {"lat": 28.8717, "lng": 105.4423, "province": "四川省", "timezone": "Asia/Shanghai"},
    "遵义": {"lat": 27.7256, "lng": 106.9272, "province": "贵州省", "timezone": "Asia/Shanghai"},
    "大理": {"lat": 25.6065, "lng": 100.2676, "province": "云南省", "timezone": "Asia/Shanghai"},
    "丽江": {"lat": 26.8721, "lng": 100.2288, "province": "云南省", "timezone": "Asia/Shanghai"},
    "桂林": {"lat": 25.2738, "lng": 110.2900, "province": "广西", "timezone": "Asia/Shanghai"},
    "三亚": {"lat": 18.2533, "lng": 109.5117, "province": "海南省", "timezone": "Asia/Shanghai"},
    "海口": {"lat": 20.0174, "lng": 110.3492, "province": "海南省", "timezone": "Asia/Shanghai"},
    
    # 国际城市
    "东京": {"lat": 35.6762, "lng": 139.6503, "province": "日本", "timezone": "Asia/Tokyo"},
    "大阪": {"lat": 34.6937, "lng": 135.5023, "province": "日本", "timezone": "Asia/Tokyo"},
    "首尔": {"lat": 37.5665, "lng": 126.9780, "province": "韩国", "timezone": "Asia/Seoul"},
    "新加坡": {"lat": 1.3521, "lng": 103.8198, "province": "新加坡", "timezone": "Asia/Singapore"},
    "曼谷": {"lat": 13.7563, "lng": 100.5018, "province": "泰国", "timezone": "Asia/Bangkok"},
    "吉隆坡": {"lat": 3.1390, "lng": 101.6869, "province": "马来西亚", "timezone": "Asia/Kuala_Lumpur"},
    "雅加达": {"lat": -6.2088, "lng": 106.8456, "province": "印尼", "timezone": "Asia/Jakarta"},
    "马尼拉": {"lat": 14.5995, "lng": 120.9842, "province": "菲律宾", "timezone": "Asia/Manila"},
    "河内": {"lat": 21.0278, "lng": 105.8342, "province": "越南", "timezone": "Asia/Ho_Chi_Minh"},
    "胡志明": {"lat": 10.8231, "lng": 106.6297, "province": "越南", "timezone": "Asia/Ho_Chi_Minh"},
    "伦敦": {"lat": 51.5074, "lng": -0.1278, "province": "英国", "timezone": "Europe/London"},
    "巴黎": {"lat": 48.8566, "lng": 2.3522, "province": "法国", "timezone": "Europe/Paris"},
    "柏林": {"lat": 52.5200, "lng": 13.4050, "province": "德国", "timezone": "Europe/Berlin"},
    "罗马": {"lat": 41.9028, "lng": 12.4964, "province": "意大利", "timezone": "Europe/Rome"},
    "马德里": {"lat": 40.4168, "lng": -3.7038, "province": "西班牙", "timezone": "Europe/Madrid"},
    "阿姆斯特丹": {"lat": 52.3676, "lng": 4.9041, "province": "荷兰", "timezone": "Europe/Amsterdam"},
    "莫斯科": {"lat": 55.7558, "lng": 37.6173, "province": "俄罗斯", "timezone": "Europe/Moscow"},
    "纽约": {"lat": 40.7128, "lng": -74.0060, "province": "美国", "timezone": "America/New_York"},
    "洛杉矶": {"lat": 34.0522, "lng": -118.2437, "province": "美国", "timezone": "America/Los_Angeles"},
    "芝加哥": {"lat": 41.8781, "lng": -87.6298, "province": "美国", "timezone": "America/Chicago"},
    "旧金山": {"lat": 37.7749, "lng": -122.4194, "province": "美国", "timezone": "America/Los_Angeles"},
    "西雅图": {"lat": 47.6062, "lng": -122.3321, "province": "美国", "timezone": "America/Los_Angeles"},
    "波士顿": {"lat": 42.3601, "lng": -71.0589, "province": "美国", "timezone": "America/New_York"},
    "华盛顿": {"lat": 38.9072, "lng": -77.0369, "province": "美国", "timezone": "America/New_York"},
    "多伦多": {"lat": 43.6532, "lng": -79.3832, "province": "加拿大", "timezone": "America/Toronto"},
    "温哥华": {"lat": 49.2827, "lng": -123.1207, "province": "加拿大", "timezone": "America/Vancouver"},
    "悉尼": {"lat": -33.8688, "lng": 151.2093, "province": "澳大利亚", "timezone": "Australia/Sydney"},
    "墨尔本": {"lat": -37.8136, "lng": 144.9631, "province": "澳大利亚", "timezone": "Australia/Melbourne"},
    "奥克兰": {"lat": -36.8485, "lng": 174.7633, "province": "新西兰", "timezone": "Pacific/Auckland"},
}

def find_city(city_name: str) -> dict:
    """根据城市名查找城市信息，支持模糊匹配"""
    city_name = city_name.strip()
    
    # 直接匹配
    if city_name in CITIES:
        return {"name": city_name, **CITIES[city_name]}
    
    # 带"市"后缀匹配
    if city_name + "市" in CITIES:
        city = city_name + "市"
        return {"name": city, **CITIES[city]}
    
    # 去掉"市"后缀匹配
    if city_name.endswith("市") and city_name[:-1] in CITIES:
        city = city_name[:-1]
        return {"name": city, **CITIES[city]}
    
    # 模糊匹配
    for city, info in CITIES.items():
        if city_name in city or city in city_name:
            return {"name": city, **info}
    
    return None

def get_all_cities() -> list:
    """获取所有城市列表"""
    return [{"name": name, **info} for name, info in CITIES.items()]
