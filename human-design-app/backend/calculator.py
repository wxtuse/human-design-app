# Human Design Calculator
# 人类图核心计算逻辑

import swisseph as swe
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import math

# 设置星历数据路径
swe.set_ephe_path('/usr/share/ephemeris' if __import__('os').path.exists('/usr/share/ephemeris') else '.')

# 64卦闸门序列（按黄道度数从0开始排列）
GATE_SEQUENCE = [
    41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17, 21, 51, 42, 3,
    27, 24, 2, 23, 8, 20, 16, 35, 45, 12, 15, 52, 39, 53, 62, 56,
    31, 33, 7, 4, 29, 59, 40, 64, 47, 6, 46, 18, 48, 57, 32, 50,
    28, 44, 1, 43, 14, 34, 9, 5, 26, 11, 10, 58, 38, 54, 61, 60
]

# 能量中心闸门映射
CENTERS_GATES = {
    "Head": [64, 61, 63],
    "Ajna": [47, 24, 4, 17, 43, 11],
    "Throat": [62, 23, 56, 35, 12, 45, 33, 8, 31, 20, 16],
    "G": [1, 2, 7, 10, 13, 15, 25, 46],
    "Heart": [21, 40, 26, 51],
    "Sacral": [5, 14, 29, 34, 9, 3, 42, 27, 59],
    "SolarPlexus": [6, 37, 22, 36, 30, 55, 49],
    "Spleen": [18, 28, 32, 50, 44, 57, 48],
    "Root": [53, 60, 52, 19, 39, 41, 38, 54, 58]
}

# 通道定义
CHANNELS = {
    (64, 47): "抽象通道",
    (61, 24): "意识通道",
    (63, 4): "逻辑通道",
    (17, 62): "接受通道",
    (43, 23): "构建通道",
    (11, 56): "好奇通道",
    (35, 36): "瞬变通道",
    (12, 22): "开放通道",
    (45, 21): "金钱通道",
    (33, 13): "遗忘通道",
    (8, 1): "灵感通道",
    (31, 7): "领导通道",
    (20, 10): "唤醒通道",
    (20, 34): "魅力通道",
    (20, 57): "波动通道",
    (10, 57): "完美形式通道",
    (10, 34): "探索通道",
    (34, 57): "力量通道",
    (2, 14): "节拍通道",
    (15, 5): "节奏通道",
    (46, 29): "发现通道",
    (25, 51): "启动通道",
    (26, 44): "投降通道",
    (40, 37): "社区通道",
    (6, 59): "亲密通道",
    (55, 39): "情绪通道",
    (30, 41): "认可通道",
    (49, 19): "合成通道",
    (18, 58): "判断通道",
    (28, 38): "斗争通道",
    (32, 54): "蜕变通道",
    (50, 27): "保护通道",
    (48, 16): "波长通道",
    (53, 42): "成熟通道",
    (60, 3): "突变通道",
    (52, 9): "专注通道",
}

# 行星列表
PLANETS = ['Sun', 'Moon', 'Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto']
PLANET_IDS = [swe.SUN, swe.MOON, swe.MERCURY, swe.VENUS, swe.MARS, 
              swe.JUPITER, swe.SATURN, swe.URANUS, swe.NEPTUNE, swe.PLUTO]


def longitude_to_gate(longitude: float) -> Tuple[int, int]:
    """
    将黄道经度转换为闸门和爻
    每个爻 = 0.9375度，每个卦 = 5.625度
    """
    # 标准化到0-360度
    lon = longitude % 360
    
    # 计算闸门索引（每个闸门5.625度）
    gate_index = int(lon / 5.625) % 64
    gate = GATE_SEQUENCE[gate_index]
    
    # 计算爻（每个爻0.9375度）
    remainder = lon % 5.625
    line = int(remainder / 0.9375) + 1
    if line > 6:
        line = 6
    
    return gate, line


def calculate_planet_positions(year: int, month: int, day: int, hour: float, lat: float, lng: float) -> Dict[str, Tuple[int, int]]:
    """
    计算指定时间的行星位置（返回闸门和爻）
    """
    # 转换为Julian Day
    jd = swe.julday(year, month, day, hour)
    
    positions = {}
    for planet_name, planet_id in zip(PLANETS, PLANET_IDS):
        result = swe.calc_ut(jd, planet_id, swe.EQU2TOPO_EQU)
        longitude = result[0][0]
        gate, line = longitude_to_gate(longitude)
        positions[planet_name] = (gate, line)
    
    return positions


def calculate_design_time(birth_date: datetime) -> datetime:
    """
    计算设计时间（出生前约88天，太阳移动88度）
    """
    # 88天是一个近似值，精确计算需要迭代
    # 简化处理：直接减去88天
    return birth_date - timedelta(days=88)


def get_activated_gates(positions: Dict[str, Tuple[int, int]]) -> List[int]:
    """
    从行星位置获取激活的闸门列表
    """
    return [pos[0] for pos in positions.values()]


def find_active_channels(gates: List[int]) -> List[Tuple[int, int]]:
    """
    根据激活的闸门找出激活的通道
    """
    active_channels = []
    gate_set = set(gates)
    
    for (gate1, gate2), channel_name in CHANNELS.items():
        if gate1 in gate_set and gate2 in gate_set:
            active_channels.append((gate1, gate2))
    
    return active_channels


def get_defined_centers(active_channels: List[Tuple[int, int]]) -> List[str]:
    """
    根据激活的通道获取已定义的能量中心
    """
    defined = set()
    
    for gate1, gate2 in active_channels:
        # 找到这两个闸门分别属于哪个中心
        for center, gates in CENTERS_GATES.items():
            if gate1 in gates:
                defined.add(center)
            if gate2 in gates:
                defined.add(center)
    
    return list(defined)


def determine_type(defined_centers: List[str], active_channels: List[Tuple[int, int]]) -> str:
    """
    确定人类图类型
    """
    has_sacral = "Sacral" in defined_centers
    
    # 检查是否有Motor到Throat的通道
    motor_centers = ["Heart", "SolarPlexus", "Sacral", "Root"]
    motor_to_throat = False
    
    for gate1, gate2 in active_channels:
        # 检查通道是否连接Motor和Throat
        gate1_center = None
        gate2_center = None
        for center, gates in CENTERS_GATES.items():
            if gate1 in gates:
                gate1_center = center
            if gate2 in gates:
                gate2_center = center
        
        centers_in_channel = {gate1_center, gate2_center}
        if "Throat" in centers_in_channel:
            other_center = (centers_in_channel - {"Throat"}).pop() if len(centers_in_channel) > 1 else None
            if other_center in motor_centers:
                motor_to_throat = True
    
    if has_sacral:
        if motor_to_throat:
            return "显化生产者"
        else:
            return "生产者"
    else:
        if motor_to_throat:
            return "显化者"
        elif len(defined_centers) > 0:
            return "投射者"
        else:
            return "反映者"


def determine_authority(defined_centers: List[str]) -> str:
    """
    确定权威类型（按优先级）
    """
    if "SolarPlexus" in defined_centers:
        return "情绪权威"
    elif "Sacral" in defined_centers:
        return "骶骨权威"
    elif "Spleen" in defined_centers:
        return "直觉权威"
    elif "Heart" in defined_centers:
        return "自我权威"
    elif "G" in defined_centers:
        return "自我投射权威"
    elif "Ajna" in defined_centers:
        return "思维投射权威"
    else:
        return "环境权威"


def determine_profile(conscious_line: int, unconscious_line: int) -> str:
    """
    确定轮廓（Profile）
    """
    return f"{conscious_line}/{unconscious_line}"


def determine_definition(defined_centers: List[str]) -> str:
    """
    确定定义类型
    """
    count = len(defined_centers)
    if count == 0:
        return "无定义"
    elif count <= 3:
        return "一分人"
    elif count <= 6:
        return "二分人"
    elif count <= 8:
        return "三分人"
    else:
        return "四分人"


def calculate_human_design(
    year: int, 
    month: int, 
    day: int, 
    hour: int, 
    minute: int,
    lat: float, 
    lng: float
) -> Dict:
    """
    主计算函数：计算完整的人类图
    """
    # 出生时间（UTC，简化处理，实际需要时区转换）
    birth_hour_decimal = hour + minute / 60.0
    
    # 计算意识行星位置
    conscious_positions = calculate_planet_positions(year, month, day, birth_hour_decimal, lat, lng)
    
    # 计算设计时间（出生前88天）
    birth_date = datetime(year, month, day, hour, minute)
    design_date = calculate_design_time(birth_date)
    design_hour_decimal = design_date.hour + design_date.minute / 60.0
    
    # 计算潜意识行星位置
    unconscious_positions = calculate_planet_positions(
        design_date.year, design_date.month, design_date.day, 
        design_hour_decimal, lat, lng
    )
    
    # 获取激活的闸门
    conscious_gates = get_activated_gates(conscious_positions)
    unconscious_gates = get_activated_gates(unconscious_positions)
    all_gates = list(set(conscious_gates + unconscious_gates))
    
    # 找出激活的通道
    active_channels = find_active_channels(all_gates)
    
    # 获取已定义的能量中心
    defined_centers = get_defined_centers(active_channels)
    
    # 确定类型
    hd_type = determine_type(defined_centers, active_channels)
    
    # 确定权威
    authority = determine_authority(defined_centers)
    
    # 确定轮廓（使用太阳爻）
    conscious_line = conscious_positions['Sun'][1]
    unconscious_line = unconscious_positions['Sun'][1]
    profile = determine_profile(conscious_line, unconscious_line)
    
    # 确定定义
    definition = determine_definition(defined_centers)
    
    return {
        "type": hd_type,
        "authority": authority,
        "profile": profile,
        "definition": definition,
        "defined_centers": defined_centers,
        "active_channels": active_channels,
        "conscious_gates": conscious_gates,
        "unconscious_gates": unconscious_gates,
        "conscious_positions": conscious_positions,
        "unconscious_positions": unconscious_positions,
    }
