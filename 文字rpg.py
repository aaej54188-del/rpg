import tkinter as tk
import random
import time

# 玩家初始屬性
player = {
    "name": "勇者",
    "level": 1,
    "exp": 0,
    "next_exp": 10,
    "points": 0,  # 升級可分配屬性點
    # 基礎屬性
    "STR": 5,
    "INT": 5,
    "DEX": 5,
    "CON": 5,
    "LUK": 5,
    "WIS": 5,
    "AGI": 5,
    "VIT": 5,
    "MEN": 5,
    # 衍生屬性
    "HP": 0,
    "MP": 0,
    "ATK": 0,
    "MATK": 0,
    "DEF": 0,
    "MDEF": 0,
    "HIT": 0,
    "SPD": 0,
    "gold": 0  # 初始金錢
}

monster = {}

# 怪物資料庫
monster_list = [
    {"name": "史萊姆", "HP": 20, "ATK": 4, "DEF": 1, "EXP": 5, "gold_min": 2, "gold_max": 5},
    {"name": "哥布林", "HP": 35, "ATK": 6, "DEF": 3, "EXP": 10, "gold_min": 5, "gold_max": 10},
    {"name": "骷髏戰士", "HP": 50, "ATK": 8, "DEF": 5, "EXP": 15, "gold_min": 8, "gold_max": 15},
    {"name": "巨鼠", "HP": 15, "ATK": 3, "DEF": 1, "EXP": 3, "gold_min": 1, "gold_max": 3},
    {"name": "狼人", "HP": 60, "ATK": 10, "DEF": 6, "EXP": 20, "gold_min": 10, "gold_max": 20},
    {"name": "巫師學徒", "HP": 40, "ATK": 5, "DEF": 2, "EXP": 12, "gold_min": 6, "gold_max": 12},
    {"name": "毒蛇", "HP": 30, "ATK": 7, "DEF": 1, "EXP": 8, "gold_min": 4, "gold_max": 8},
    {"name": "哥布林弓手", "HP": 25, "ATK": 6, "DEF": 2, "EXP": 9, "gold_min": 5, "gold_max": 10},
    {"name": "骷髏弓箭手", "HP": 35, "ATK": 7, "DEF": 3, "EXP": 12, "gold_min": 6, "gold_max": 12},
    {"name": "小惡魔", "HP": 45, "ATK": 9, "DEF": 4, "EXP": 18, "gold_min": 8, "gold_max": 15},
    {"name": "巨螃蟹", "HP": 50, "ATK": 6, "DEF": 10, "EXP": 20, "gold_min": 10, "gold_max": 20},
    {"name": "飛天蝙蝠", "HP": 25, "ATK": 5, "DEF": 1, "EXP": 7, "gold_min": 3, "gold_max": 7},
    {"name": "石像魔", "HP": 80, "ATK": 12, "DEF": 12, "EXP": 25, "gold_min": 15, "gold_max": 25},
    {"name": "狼人戰士", "HP": 70, "ATK": 14, "DEF": 7, "EXP": 28, "gold_min": 15, "gold_max": 28},
    {"name": "巫師", "HP": 50, "ATK": 10, "DEF": 4, "EXP": 20, "gold_min": 10, "gold_max": 20},
    {"name": "冰霜巨人", "HP": 100, "ATK": 15, "DEF": 10, "EXP": 35, "gold_min": 20, "gold_max": 35},
    {"name": "火焰惡魔", "HP": 60, "ATK": 18, "DEF": 5, "EXP": 30, "gold_min": 15, "gold_max": 30},
    {"name": "毒蜘蛛", "HP": 30, "ATK": 7, "DEF": 2, "EXP": 10, "gold_min": 5, "gold_max": 10},
    {"name": "地精工匠", "HP": 40, "ATK": 5, "DEF": 3, "EXP": 12, "gold_min": 6, "gold_max": 12},
    {"name": "食人花", "HP": 45, "ATK": 8, "DEF": 4, "EXP": 18, "gold_min": 8, "gold_max": 15},
    {"name": "黑暗騎士", "HP": 90, "ATK": 20, "DEF": 12, "EXP": 40, "gold_min": 25, "gold_max": 40},
    {"name": "骷髏法師", "HP": 55, "ATK": 12, "DEF": 5, "EXP": 22, "gold_min": 12, "gold_max": 22},
    {"name": "風精靈", "HP": 35, "ATK": 6, "DEF": 2, "EXP": 10, "gold_min": 5, "gold_max": 10},
    {"name": "地精弓手", "HP": 30, "ATK": 7, "DEF": 3, "EXP": 12, "gold_min": 6, "gold_max": 12},
    {"name": "火蜥蜴", "HP": 25, "ATK": 8, "DEF": 2, "EXP": 10, "gold_min": 5, "gold_max": 10},
    {"name": "雷電魔像", "HP": 80, "ATK": 18, "DEF": 10, "EXP": 35, "gold_min": 20, "gold_max": 35},
    {"name": "毒液魔王", "HP": 100, "ATK": 20, "DEF": 15, "EXP": 40, "gold_min": 25, "gold_max": 40},
    {"name": "森林巨人", "HP": 120, "ATK": 15, "DEF": 12, "EXP": 45, "gold_min": 30, "gold_max": 50},
    {"name": "沙漠土狼", "HP": 40, "ATK": 8, "DEF": 4, "EXP": 15, "gold_min": 8, "gold_max": 15},
    {"name": "夜行幽靈", "HP": 35, "ATK": 10, "DEF": 2, "EXP": 18, "gold_min": 10, "gold_max": 18},
    {"name": "深海章魚", "HP": 90, "ATK": 15, "DEF": 8, "EXP": 35, "gold_min": 20, "gold_max": 35},
    {"name": "熔岩巨人", "HP": 110, "ATK": 20, "DEF": 15, "EXP": 50, "gold_min": 30, "gold_max": 50},
    {"name": "影子刺客", "HP": 60, "ATK": 18, "DEF": 6, "EXP": 28, "gold_min": 15, "gold_max": 28},
    {"name": "狂風精靈", "HP": 50, "ATK": 14, "DEF": 4, "EXP": 25, "gold_min": 12, "gold_max": 25},
    {"name": "熔岩蜥蜴", "HP": 45, "ATK": 12, "DEF": 5, "EXP": 22, "gold_min": 10, "gold_max": 22},
    {"name": "魔化熊", "HP": 70, "ATK": 16, "DEF": 8, "EXP": 30, "gold_min": 15, "gold_max": 30},
    {"name": "巨石魔像", "HP": 100, "ATK": 18, "DEF": 12, "EXP": 40, "gold_min": 25, "gold_max": 40},
    {"name": "沙漠毒蠍", "HP": 35, "ATK": 10, "DEF": 3, "EXP": 18, "gold_min": 10, "gold_max": 18},
    {"name": "暗影獵手", "HP": 60, "ATK": 20, "DEF": 6, "EXP": 30, "gold_min": 15, "gold_max": 30},
    {"name": "熾焰魔犬", "HP": 75, "ATK": 22, "DEF": 8, "EXP": 35, "gold_min": 18, "gold_max": 35},
    {"name": "冰霜巨狼", "HP": 80, "ATK": 24, "DEF": 10, "EXP": 38, "gold_min": 20, "gold_max": 38},
    {"name": "死亡樹精", "HP": 90, "ATK": 18, "DEF": 12, "EXP": 40, "gold_min": 25, "gold_max": 40},
]

# 魔法技能列表（加上 CD）
skills = [
    {"name": "火球術", "MP": 5, "威力": 10, "屬性": "MATK", "CD": 3, "last_used": -10},
    {"name": "治癒術", "MP": 5, "威力": 10, "屬性": "WIS", "CD": 2, "last_used": -10},
    {"name": "閃電術", "MP": 8, "威力": 15, "屬性": "MATK", "CD": 5, "last_used": -10}
]

# 怪物技能範例（每個怪物可有多個技能）
monster_skills = {
    "史萊姆": [
        {"name": "黏液攻擊", "威力": 3, "type": "physical", "CD": 2, "last_used": -10}
    ],
    "哥布林": [
        {"name": "快速斬擊", "威力": 6, "type": "physical", "CD": 3, "last_used": -10},
        {"name": "嘲諷", "威力": 0, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "骷髏戰士": [
        {"name": "骨盾防禦", "威力": 0, "type": "buff", "CD": 5, "last_used": -10},
        {"name": "骨劍突刺", "威力": 10, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "巨鼠": [
        {"name": "鼠牙咬擊", "威力": 4, "type": "physical", "CD": 2, "last_used": -10}
    ],
    "狼人": [
        {"name": "利爪連擊", "威力": 8, "type": "physical", "CD": 3, "last_used": -10},
        {"name": "嗥叫", "威力": 0, "type": "buff", "CD": 4, "last_used": -10}
    ],
    "巫師學徒": [
        {"name": "魔法飛彈", "威力": 7, "type": "magic", "CD": 3, "last_used": -10}
    ],
    "毒蛇": [
        {"name": "毒液噴射", "威力": 5, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "哥布林弓手": [
        {"name": "箭雨", "威力": 8, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "骷髏弓箭手": [
        {"name": "骷髏箭", "威力": 9, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "小惡魔": [
        {"name": "惡魔火球", "威力": 10, "type": "magic", "CD": 4, "last_used": -10}
    ],
    "巨螃蟹": [
        {"name": "巨鉗夾擊", "威力": 12, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "飛天蝙蝠": [
        {"name": "超音波", "威力": 6, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "石像魔": [
        {"name": "石化凝視", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10},
        {"name": "重擊", "威力": 15, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "狼人戰士": [
        {"name": "狂暴衝鋒", "威力": 14, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "巫師": [
        {"name": "火焰彈", "威力": 12, "type": "magic", "CD": 4, "last_used": -10}
    ],
    "冰霜巨人": [
        {"name": "冰凍拳", "威力": 15, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "火焰惡魔": [
        {"name": "烈焰爆發", "威力": 18, "type": "magic", "CD": 5, "last_used": -10}
    ],
    "毒蜘蛛": [
        {"name": "毒刺", "威力": 7, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "地精工匠": [
        {"name": "機械炸彈", "威力": 10, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "食人花": [
        {"name": "花粉麻痺", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10}
    ],
    "黑暗騎士": [
        {"name": "黑暗斬擊", "威力": 20, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "骷髏法師": [
        {"name": "骷髏火球", "威力": 12, "type": "magic", "CD": 4, "last_used": -10}
    ],
    "風精靈": [
        {"name": "疾風斬", "威力": 10, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "地精弓手": [
        {"name": "毒箭", "威力": 8, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "火蜥蜴": [
        {"name": "火焰吐息", "威力": 10, "type": "magic", "CD": 4, "last_used": -10}
    ],
    "雷電魔像": [
        {"name": "雷擊", "威力": 18, "type": "magic", "CD": 5, "last_used": -10}
    ],
    "毒液魔王": [
        {"name": "劇毒爆發", "威力": 20, "type": "debuff", "CD": 5, "last_used": -10}
    ],
    "森林巨人": [
        {"name": "藤蔓纏繞", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10}
    ],
    "沙漠土狼": [
        {"name": "沙暴", "威力": 8, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "夜行幽靈": [
        {"name": "恐懼尖叫", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10}
    ],
    "深海章魚": [
        {"name": "墨汁噴射", "威力": 10, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "熔岩巨人": [
        {"name": "熔岩衝擊", "威力": 20, "type": "magic", "CD": 5, "last_used": -10}
    ],
    "影子刺客": [
        {"name": "暗影突襲", "威力": 18, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "狂風精靈": [
        {"name": "旋風斬", "威力": 14, "type": "physical", "CD": 3, "last_used": -10}
    ],
    "熔岩蜥蜴": [
        {"name": "熔岩彈", "威力": 12, "type": "magic", "CD": 4, "last_used": -10}
    ],
    "魔化熊": [
        {"name": "熊掌重擊", "威力": 16, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "巨石魔像": [
        {"name": "巨石砸擊", "威力": 18, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "沙漠毒蠍": [
        {"name": "毒蠍尾刺", "威力": 10, "type": "debuff", "CD": 4, "last_used": -10}
    ],
    "暗影獵手": [
        {"name": "獵殺一擊", "威力": 20, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "熾焰魔犬": [
        {"name": "熾焰咆哮", "威力": 22, "type": "magic", "CD": 5, "last_used": -10}
    ],
    "冰霜巨狼": [
        {"name": "冰霜咬擊", "威力": 24, "type": "physical", "CD": 4, "last_used": -10}
    ],
    "死亡樹精": [
        {"name": "枯萎詛咒", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10}
    ]
}

game_turn = 0  # 每次玩家操作時增加
# 自動戰鬥旗標
auto_battle = False

# 商店物品
shop_items = [
    {"name": "小型回復藥水", "type": "heal", "price": 10, "heal": 20},
    {"name": "中型回復藥水", "type": "heal", "price": 25, "heal": 50},
    {"name": "小型魔力藥水", "type": "mp", "price": 10, "mp": 15},
    {"name": "大魔力藥水", "type": "mp", "price": 30, "mp": 40}
]

boss_list = [
    {
        "name": "熾焰巨龍",
        "level": 10,
        "HP": 200, "ATK": 25, "DEF": 10, "EXP": 100, "gold_min": 50, "gold_max": 100,
        "elite": True,
        "skills": [
            {"name": "火焰吐息", "威力": 40, "type": "magic", "CD": 3, "last_used": -10},
            {"name": "利爪猛擊", "威力": 20, "type": "physical", "CD": 2, "last_used": -10}
        ]
    },
    {
        "name": "冰霜魔王",
        "level": 20,
        "HP": 350, "ATK": 30, "DEF": 15, "EXP": 200, "gold_min": 100, "gold_max": 200,
        "elite": True,
        "skills": [
            {"name": "冰霜新星", "威力": 50, "type": "magic", "CD": 3, "last_used": -10},
            {"name": "寒冰之刃", "威力": 25, "type": "physical", "CD": 2, "last_used": -10}
        ]
    },
    {
        "name": "雷霆巨人",
        "level": 30,
        "HP": 500, "ATK": 40, "DEF": 20, "EXP": 300, "gold_min": 150, "gold_max": 300,
        "elite": True,
        "skills": [
            {"name": "雷霆轟擊", "威力": 60, "type": "magic", "CD": 4, "last_used": -10},
            {"name": "巨拳砸地", "威力": 30, "type": "physical", "CD": 3, "last_used": -10}
        ]
    },
    {
        "name": "深淵魔女",
        "level": 40,
        "HP": 600, "ATK": 35, "DEF": 25, "EXP": 400, "gold_min": 200, "gold_max": 400,
        "elite": True,
        "skills": [
            {"name": "黑暗箭雨", "威力": 55, "type": "magic", "CD": 3, "last_used": -10},
            {"name": "詛咒之觸", "威力": 0, "type": "debuff", "CD": 4, "last_used": -10}
        ]
    },
    {
        "name": "血腥食人魔",
        "level": 50,
        "HP": 750, "ATK": 50, "DEF": 30, "EXP": 500, "gold_min": 250, "gold_max": 500,
        "elite": True,
        "skills": [
            {"name": "猛力撕裂", "威力": 60, "type": "physical", "CD": 3, "last_used": -10},
            {"name": "嗜血咆哮", "威力": 0, "type": "buff", "CD": 4, "last_used": -10}
        ]
    },
    {
        "name": "幻影刺客",
        "level": 60,
        "HP": 850, "ATK": 55, "DEF": 35, "EXP": 600, "gold_min": 300, "gold_max": 600,
        "elite": True,
        "skills": [
            {"name": "暗影突襲", "威力": 70, "type": "physical", "CD": 3, "last_used": -10},
            {"name": "消失之舞", "威力": 0, "type": "buff", "CD": 5, "last_used": -10}
        ]
    },
    {
        "name": "煉獄死神",
        "level": 70,
        "HP": 1000, "ATK": 70, "DEF": 40, "EXP": 700, "gold_min": 400, "gold_max": 800,
        "elite": True,
        "skills": [
            {"name": "死神鐮刀", "威力": 90, "type": "physical", "CD": 4, "last_used": -10},
            {"name": "靈魂吸取", "威力": 60, "type": "magic", "CD": 5, "last_used": -10}
        ]
    },
    {
        "name": "狂暴巨獸",
        "level": 80,
        "HP": 1200, "ATK": 85, "DEF": 50, "EXP": 900, "gold_min": 500, "gold_max": 1000,
        "elite": True,
        "skills": [
            {"name": "狂野衝撞", "威力": 80, "type": "physical", "CD": 3, "last_used": -10},
            {"name": "地裂之吼", "威力": 0, "type": "debuff", "CD": 4, "last_used": -10}
        ]
    },
    {
        "name": "時空守護者",
        "level": 90,
        "HP": 1400, "ATK": 100, "DEF": 60, "EXP": 1200, "gold_min": 600, "gold_max": 1200,
        "elite": True,
        "skills": [
            {"name": "時間停止", "威力": 0, "type": "debuff", "CD": 5, "last_used": -10},
            {"name": "次元斬擊", "威力": 120, "type": "physical", "CD": 4, "last_used": -10}
        ]
    },
    {
        "name": "終焉龍王",
        "level": 100,
        "HP": 2000, "ATK": 150, "DEF": 80, "EXP": 2000, "gold_min": 1000, "gold_max": 2000,
        "elite": True,
        "skills": [
            {"name": "末日火焰", "威力": 200, "type": "magic", "CD": 5, "last_used": -10},
            {"name": "毀滅龍息", "威力": 150, "type": "physical", "CD": 3, "last_used": -10}
        ]
    }
]

def check_boss_encounter(player_level):
    """
    每 10 級遇到對應 Boss
    """
    for boss in boss_list:
        if player_level == boss["level"]:
            return boss.copy()
    return None

# 計算衍生屬性
def calc_derived_stats():
    player["MAX_HP"] = 50 + player["CON"]*5 + player["VIT"]*3
    player["MAX_MP"] = 30 + player["MEN"]*5 + player["WIS"]*3
    player["ATK"] = player["STR"]*2 + player["DEX"]
    player["MATK"] = player["INT"]*2 + player["WIS"]
    player["DEF"] = player["VIT"]*2 + player["CON"]
    player["MDEF"] = player["MEN"]*2 + player["WIS"]
    player["HIT"] = 75 + player["DEX"]*2
    player["SPD"] = player["AGI"]*2

calc_derived_stats()

# GUI 主視窗
root = tk.Tk()
root.title("文字RPG")
root.geometry("700x450")

# 左邊遊戲訊息
text_area = tk.Label(root, text="歡迎來到《文字RPG》！", wraplength=380, justify="left", anchor="nw")
text_area.pack(side="left", fill="both", expand=True, padx=10, pady=10)

# 右邊角色狀態
status_area = tk.Label(root, text="", justify="left", anchor="nw", font=("Courier", 10))
status_area.pack(side="right", fill="y", padx=10, pady=10)

# 下方按鈕框架
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

# 更新訊息區
def update_text(msg):
    text_area.config(text=msg)
    update_status()

# 更新角色狀態
def update_status():
    status = (
        f"【{player['name']} 狀態】\n"
        f"等級: {player['level']}\n"
        f"EXP: {player['exp']}/{player['next_exp']}\n"
        f"屬性點: {player['points']}\n"
        f"金幣: {player['gold']}\n\n"
        f"STR:{player['STR']}  INT:{player['INT']}  DEX:{player['DEX']}\n"
        f"CON:{player['CON']}  LUK:{player['LUK']}  WIS:{player['WIS']}\n"
        f"AGI:{player['AGI']}  VIT:{player['VIT']}  MEN:{player['MEN']}\n\n"
        f"HP:{player['HP']}/{player['MAX_HP']}  MP:{player['MP']}/{player['MAX_MP']}\n"
        f"ATK:{player['ATK']}  MATK:{player['MATK']}\n"
        f"DEF:{player['DEF']}  MDEF:{player['MDEF']}\n"
        f"HIT:{player['HIT']}  SPD:{player['SPD']}\n"
    )
    status_area.config(text=status)

# 主選單
def show_main_menu():
    update_text("=== 《文字RPG》 ===\n\n1. 開始遊戲\n2. 離開遊戲")
    for widget in button_frame.winfo_children():
        widget.destroy()
    tk.Button(button_frame, text="開始遊戲", command=start_game).pack(pady=5)
    tk.Button(button_frame, text="離開遊戲", command=root.quit).pack(pady=5)

def generate_monster(base_monster):
    """
    base_monster: dict, 原始怪物資料
    回傳怪物 dict，可能變成菁英怪
    """
    monster = base_monster.copy()
    # 5% 機率生成菁英怪
    if random.random() < 0.05:
        monster["name"] = "★菁英 " + monster["name"]
        monster["HP"] = int(monster["HP"] * 2)
        monster["ATK"] = int(monster["ATK"] * 1.5)
        monster["DEF"] = int(monster["DEF"] * 1.5)
        monster["EXP"] = int(monster.get("EXP", 10) * 2)
        monster["gold_min"] = monster.get("gold_min", monster.get("EXP", 5)) * 2
        monster["gold_max"] = monster.get("gold_max", monster.get("EXP", 10)) * 2
        monster["elite"] = True
    else:
        monster["elite"] = False
    return monster

# 產生隨機怪物
def spawn_monster():
    global monster
    base = random.choice(monster_list)
    monster = generate_monster(base)
    if monster["elite"]:
        msg = f"=== 關卡冒險 ===\n你遇到了一隻菁英怪：{monster['name']}！能力大幅提升！"
    else:
        msg = f"=== 關卡冒險 ===\n你遇到了一隻 {monster['name']}！"
    return msg


# 開始遊戲
def start_game():
    calc_derived_stats()
    player["HP"] = 50 + player["CON"]*5 + player["VIT"]*3  # 回滿血
    player["MP"] = 30 + player["MEN"]*5 + player["WIS"]*3  # 回滿魔
    msg = spawn_monster()
    battle_screen(msg)

def choose_boss():
    update_text("請選擇要挑戰的BOSS：")
    for widget in button_frame.winfo_children():
        widget.destroy()
    for boss in boss_list:
        tk.Button(
            button_frame,
            text=boss["name"],
            command=lambda b=boss: start_boss_battle(b)
        ).pack(pady=2)
    tk.Button(button_frame, text="返回戰鬥", command=battle_screen).pack(pady=5)

def start_boss_battle(boss=None):
    # 等級限制
    if player["level"] < 10:
        update_text("等級不足，需達 10 級才能挑戰BOSS！")
        return
    calc_derived_stats()
    player["HP"] = player["MAX_HP"]
    player["MP"] = player["MAX_MP"]
    global monster
    if boss is None:
        monster = random.choice(boss_list).copy()
    else:
        monster = boss.copy()
    msg = f"=== BOSS挑戰 ===\n你遇到BOSS：{monster['name']}！"
    battle_screen(msg)

# 單怪物戰鬥畫面
def battle_screen(msg=""):
    status = f"{player['name']} HP:{player['HP']}/{player['MAX_HP']} MP:{player['MP']}/{player['MAX_MP']} | {monster['name']} HP:{monster['HP']}"
    update_text(msg + "\n\n" + status)
    for widget in button_frame.winfo_children():
        widget.destroy()
    # 第一行按鈕
    row1 = tk.Frame(button_frame)
    row1.pack()
    tk.Button(row1, text="攻擊", command=player_attack).pack(side="left", padx=5)
    tk.Button(row1, text="防禦", command=player_defend).pack(side="left", padx=5)
    tk.Button(row1, text="魔法", command=show_magic_menu).pack(side="left", padx=5)
    tk.Button(row1, text="加點", command=show_point_allocation).pack(side="left", padx=5)
    if auto_battle:
        tk.Button(row1, text="停止自動戰鬥", command=stop_auto_battle).pack(side="left", padx=5)
    else:
        tk.Button(row1, text="啟動自動戰鬥", command=start_auto_battle).pack(side="left", padx=5)
    # 第二行只放商店按鈕
    row2 = tk.Frame(button_frame)
    row2.pack()
    tk.Button(row2, text="進入商店", command=open_shop).pack(pady=5)
    # 第三行放挑戰BOSS按鈕（改成選擇BOSS）
    row3 = tk.Frame(button_frame)
    row3.pack()
    tk.Button(row3, text="挑戰BOSS", command=choose_boss).pack(pady=5)

# 單怪物加點介面
def show_point_allocation():
    update_text("你有屬性點可以分配，請選擇加點：")
    for widget in button_frame.winfo_children():
        widget.destroy()
    for stat in ["STR","INT","DEX","CON","LUK","WIS","AGI","VIT","MEN"]:
        tk.Button(button_frame, text=f"{stat} +1", command=lambda s=stat: allocate_point(s)).pack(pady=2)
    tk.Button(button_frame, text="返回戰鬥", command=battle_screen).pack(pady=5)

# 商店介面
def open_shop():
    shop_win = tk.Toplevel(root)
    shop_win.title("商店")
    shop_win.geometry("350x300")
    shop_label = tk.Label(shop_win, text="歡迎來到商店，請選擇購買的物品：", anchor="nw", justify="left")
    shop_label.pack(pady=10)
    for item in shop_items:
        tk.Button(
            shop_win,
            text=f"{item['name']} {item['price']}G",
            command=lambda i=item: [buy_item(i), shop_win.destroy()]
        ).pack(pady=2)
    tk.Button(shop_win, text="離開商店", command=shop_win.destroy).pack(pady=10)

# 升級判定
def level_up_check(prev_msg=""):
    leveled = False
    boss_encountered = None
    while player["exp"] >= player["next_exp"]:
        player["exp"] -= player["next_exp"]
        player["level"] += 1
        player["points"] += 5
        player["next_exp"] += 10
        prev_msg += f"\n★ 升級了！等級 {player['level']}！你獲得 5 屬性點！"
        leveled = True
        boss = check_boss_encounter(player["level"])
        if boss:
            boss_encountered = boss
            global monster
            monster = boss
            prev_msg += f"\nBOSS出現！你遇到 {monster['name']}！"
    calc_derived_stats()
    player["HP"] = player["MAX_HP"]
    player["MP"] = player["MAX_MP"]
    update_text(prev_msg)
    if boss_encountered:
        battle_screen(f"你遇到BOSS：{monster['name']}！")
    elif player["points"] > 0 and leveled:
        show_point_allocation()

# 玩家攻擊（單怪物）
def player_attack():
    global game_turn
    damage = max(0, player["ATK"] - monster["DEF"])
    monster["HP"] -= damage
    msg = f"你攻擊了 {monster['name']}，造成 {damage} 傷害！"
    game_turn += 1
    if monster["HP"] <= 0:
        gold_reward = random.randint(monster["gold_min"], monster["gold_max"])
        player["gold"] += gold_reward
        player["exp"] += monster["EXP"]
        msg += f"\n你擊敗 {monster['name']}，獲得 {monster['EXP']} EXP 和 {gold_reward} 金幣！"
        level_up_check(msg)
        msg = spawn_monster()
        battle_screen(msg)
    else:
        monster_turn(msg)

# 玩家防禦（單怪物）
def player_defend():
    global game_turn
    msg = "你選擇防禦，受到的傷害減半！"
    game_turn += 1
    monster_turn(msg, defended=True)

# 魔法選單（單怪物）
def show_magic_menu():
    update_text("選擇一個魔法技能：")
    for widget in button_frame.winfo_children():
        widget.destroy()
    for skill in skills:
        remaining_cd = max(0, skill["CD"] - (game_turn - skill["last_used"]))
        if remaining_cd > 0:
            tk.Button(button_frame, text=f"{skill['name']} (CD:{remaining_cd})", state="disabled").pack(pady=2)
        else:
            tk.Button(button_frame, text=f"{skill['name']} (MP:{skill['MP']})",
                      command=lambda s=skill: cast_magic(s)).pack(pady=2)
    tk.Button(button_frame, text="返回戰鬥", command=battle_screen).pack(pady=5)

# 魔法施放（單怪物）
def cast_magic(skill):
    global game_turn
    if player["MP"] < skill["MP"]:
        update_text(f"MP不足！無法施放 {skill['name']}。")
        show_magic_menu()
        return
    player["MP"] -= skill["MP"]
    skill["last_used"] = game_turn
    if skill["name"] == "治癒術":
        heal = skill["威力"] + player["WIS"]
        player["HP"] = min(player["HP"] + heal, player["MAX_HP"])
        msg = f"你施放了 {skill['name']}，恢復了 {heal} 點生命值！"
        battle_screen(msg)
    else:
        damage = skill["威力"] + player[skill["屬性"]]
        monster["HP"] -= damage
        msg = f"你施放了 {skill['name']}，對 {monster['name']} 造成了 {damage} 點傷害！"
        if monster["HP"] <= 0:
            gold_reward = random.randint(monster["gold_min"], monster["gold_max"])
            player["gold"] += gold_reward
            player["exp"] += monster["EXP"]
            msg += f"\n你擊敗 {monster['name']}，獲得 {monster['EXP']} EXP 和 {gold_reward} 金幣！"
            level_up_check(msg)
            msg = spawn_monster()
            battle_screen(msg)
        else:
            monster_turn(msg)
    game_turn += 1

# 怪物回合（單怪物）
def monster_turn(prev_msg, defended=False):
    global game_turn
    action_msg = prev_msg + "\n"
    # 支援 boss 技能
    skills_available = monster_skills.get(monster["name"], [])
    if monster.get("skills"):
        skills_available += monster["skills"]
    skill_used = False
    random.shuffle(skills_available)
    for skill in skills_available:
        remaining_cd = max(0, skill["CD"] - (game_turn - skill["last_used"]))
        if remaining_cd == 0:
            skill["last_used"] = game_turn
            if skill["type"] == "physical":
                damage = max(0, skill["威力"] + monster["ATK"] - player["DEF"])
                if defended:
                    damage //= 2
                player["HP"] -= damage
                action_msg += f"{monster['name']} 使用 {skill['name']}，造成 {damage} 傷害！"
            elif skill["type"] == "magic":
                damage = max(0, skill["威力"] + monster.get("MATK", 0) - player["MDEF"])
                if defended:
                    damage //= 2
                player["HP"] -= damage
                action_msg += f"{monster['name']} 施放 {skill['name']}，造成 {damage} 魔法傷害！"
            elif skill["type"] == "buff":
                monster["DEF"] += 2
                action_msg += f"{monster['name']} 使用 {skill['name']}，增加防禦！"
            elif skill["type"] == "debuff":
                player["ATK"] = max(0, player["ATK"] - 2)
                action_msg += f"{monster['name']} 使用 {skill['name']}，降低你的攻擊力！"
            skill_used = True
            break
    if not skill_used:
        damage = max(0, monster["ATK"] - player["DEF"])
        if defended:
            damage //= 2
        player["HP"] -= damage
        action_msg += f"{monster['name']} 攻擊你，造成 {damage} 傷害！"
    game_turn += 1
    if player["HP"] <= 0:
        update_text(action_msg + "\n你倒下了，遊戲結束。")
        # 重設玩家狀態
        player["level"] = 1
        player["exp"] = 0
        player["next_exp"] = 10
        player["points"] = 0
        player["gold"] = 0
        player["STR"] = 5
        player["INT"] = 5
        player["DEX"] = 5
        player["CON"] = 5
        player["LUK"] = 5
        player["WIS"] = 5
        player["AGI"] = 5
        player["VIT"] = 5
        player["MEN"] = 5
        calc_derived_stats()
        player["HP"] = player["MAX_HP"]
        player["MP"] = player["MAX_MP"]
        root.after(1500, show_main_menu)  # 1.5秒後自動回主選單
    else:
        battle_screen(action_msg)

# 加點
def allocate_point(stat):
    if player["points"] <= 0:
        return
    player[stat] += 1
    player["points"] -= 1
    calc_derived_stats()
    update_status()
    if player["points"] > 0:
        show_point_allocation()
    else:
        tk.Button(button_frame, text="返回戰鬥", command=battle_screen).pack(pady=5)

# 商店購買
def buy_item(item):
    if player["gold"] < item["price"]:
        update_text(f"金幣不足，無法購買 {item['name']}！")
        return
    player["gold"] -= item["price"]
    if item["type"] == "heal":
        player["HP"] = min(player["HP"] + item["heal"], player["MAX_HP"])
        update_text(f"購買 {item['name']} 成功！回復 {item['heal']} HP。")
    elif item["type"] == "mp":
        player["MP"] = min(player["MP"] + item["mp"], player["MAX_MP"])
        update_text(f"購買 {item['name']} 成功！回復 {item['mp']} MP。")
    update_status()

# 自動戰鬥（單怪物）
def start_auto_battle():
    global auto_battle
    auto_battle = True
    auto_battle_loop()
    battle_screen("自動戰鬥啟動！")

def stop_auto_battle():
    global auto_battle
    auto_battle = False
    battle_screen("自動戰鬥已停止。")

def auto_battle_loop():
    global auto_battle
    if not auto_battle:
        return
    if player["HP"] <= 0 or monster["HP"] <= 0:
        stop_auto_battle()
        return
    # 優先魔法攻擊
    skill_used = False
    for skill in skills:
        remaining_cd = max(0, skill["CD"] - (game_turn - skill["last_used"]))
        if player["MP"] >= skill["MP"] and remaining_cd == 0 and skill["name"] != "治癒術":
            cast_magic(skill)
            skill_used = True
            break
    if not skill_used:
        player_attack()
    root.after(1000, auto_battle_loop)



show_main_menu()
root.mainloop()
