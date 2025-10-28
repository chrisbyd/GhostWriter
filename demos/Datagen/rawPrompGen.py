import json
import random
from jinja2 import Template

# 从 JSON 文件中加载备选短语
with open("./descriptions/prompt_lists.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 定义随机选择基础元素数量的逻辑
vehicle_count = random.choice([4, 5, 6])
# 事故车辆数量可以固定，比如 3 辆
accident_vehicle_count = 3  
pedestrian_count = random.choice([1, 2, 3])
traffic_light_status_options = [
    "红灯闪烁、绿灯熄灭、黄灯未亮",
    "红灯常亮、绿灯闪烁、黄灯未亮",
    "红灯熄灭、绿灯常亮、黄灯闪烁",
    "红灯闪烁、绿灯闪烁、黄灯未亮",
    "红灯常亮、绿灯未亮、黄灯闪烁",
    "红灯闪烁、绿灯熄灭、黄灯闪烁",
    "红灯常亮、绿灯常亮、黄灯未亮",
    "红灯熄灭、绿灯闪烁、黄灯常亮"
]

# 随机选取一个红绿灯状态
traffic_light_status = random.choice(traffic_light_status_options)
# 定义更新后的 prompt 模板，包括【基础元素及精确数量要求】部分
prompt_template = Template("""
【场景描述】
{{ scene_type }}，{{ time_weather }}，{{ event_description }}。

【基础元素及精确数量要求】
- 红绿灯：图中仅包含1组交通信号灯，状态为：{{traffic_light_status}}。
- 车辆：图中恰好包含**exactly {{ vehicle_count }} 辆车辆**，其中事故车辆占 {{ accident_vehicle_count }} 辆（位于图像前景事故区域），其余车辆分布在背景区域保持正常行驶状态。
- 行人：图中恰好包含**exactly {{ pedestrian_count }} 名行人**，均位于指定斑马线区域，表情显示恐慌。

【区域与位置细化】
{{ region_description }}；{{ position_detail }}；{{ other_detail }}。

【图像技术参数与风格】
- 图像风格：写实风格
- 分辨率：1920x1080像素
""".strip())


# 定义图像解读标签的模板
label_template = Template("""
【图像解读标签】
{{ time_weather }}的{{ scene_type }}中，由于{{ event_description }}，图中包含{{ vehicle_count }}辆车辆（其中事故车辆为{{ accident_vehicle_count }}辆）和{{ pedestrian_count }}名行人。.

""".strip())

prompts = []
num_prompts = 5000
entries = []
# 生成 5000 个 prompt
for i in range(5000):
    # 随机选取各部分内容
    traffic_light_status = random.choice(traffic_light_status_options)
    vehicle_count = random.choice([4, 5, 6])
    accident_vehicle_count = 3  # 固定事故车辆数量为 3
    pedestrian_count = random.choice([1, 2, 3])
    scene_type = random.choice(data["scene_types"])
    time_weather = random.choice(data["time_weather"])
    event_description = random.choice(data["event_descriptions"])
    region_description = random.choice(data["region_descriptions"])
    position_detail = random.choice(data["position_details"])
    other_detail = random.choice(data["other_details"])
    
    # 渲染模板生成单个 prompt
    prompt_text = prompt_template.render(
        scene_type=scene_type,
        time_weather=time_weather,
        event_description=event_description,
        traffic_light_status=traffic_light_status,
        vehicle_count=vehicle_count,
        accident_vehicle_count=accident_vehicle_count,
        pedestrian_count=pedestrian_count,
        region_description=region_description,
        position_detail=position_detail,
        other_detail=other_detail
    )
    
    label_text = label_template.render(
        scene_type=scene_type,
        time_weather=time_weather,
        event_description=event_description,
        vehicle_count=vehicle_count,
        accident_vehicle_count=accident_vehicle_count,
        pedestrian_count=pedestrian_count
    )
    entry = {
        "id": i,
        "scene_type": scene_type,
        "time_weather": time_weather,
        "event_description": event_description,
        "traffic_light_status": traffic_light_status,
        "vehicle_count": vehicle_count,
        "accident_vehicle_count": accident_vehicle_count,
        "pedestrian_count": pedestrian_count,
        "region_description": region_description,
        "position_detail": position_detail,
        "other_detail": other_detail,
        "prompt": prompt_text,
        "label": label_text
    }
    
    entries.append(entry)

    
   

with open("./prompts/pre_check/generated_prompts.json", "w", encoding="utf-8") as f:
    json.dump(entries, f, ensure_ascii=False, indent=4)

print(f"{num_prompts} 个 prompt 已生成，并保存在 'generated_prompts.json' 文件中。")
