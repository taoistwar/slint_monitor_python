import slint

from common.logger import app_logger


class EmojiMixin:
    def get_emoji_cats(self):
        emoji_cats = [
            {
                "name": "表情",
                "rows": [
                    {
                        "items": [
                            {"char": "😀", "desc": "笑嘻嘻"},
                            {"char": "😁", "desc": "笑嘻嘻的脸"},
                            {"char": "😂", "desc": "脸上带着喜悦的泪水"},
                            {"char": "😃", "desc": "开口笑脸"},
                            {"char": "😄", "desc": "开口笑脸和微笑的眼睛"},
                            {"char": "😅", "desc": "笑脸淌冷汗"},
                            {"char": "😆", "desc": "开口笑紧闭的眼睛"},
                            {"char": "😉", "desc": "眨眼表情"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😊", "desc": "面带微笑的眼睛"},
                            {"char": "😋", "desc": "品尝美味食物表情"},
                            {"char": "😎", "desc": "太阳镜笑脸"},
                            {"char": "😍", "desc": "面带心形眼睛"},
                            {"char": "😘", "desc": "飞吻表情"},
                            {"char": "😗", "desc": "亲吻表情"},
                            {"char": "😙", "desc": "含笑亲吻表情"},
                            {"char": "😚", "desc": "闭眼亲吻表情"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😇", "desc": "光环笑脸"},
                            {"char": "😐", "desc": "中性面"},
                            {"char": "😑", "desc": "面无表情"},
                            {"char": "😶", "desc": "没有嘴的脸"},
                            {"char": "😏", "desc": "傻笑"},
                            {"char": "😣", "desc": "坚持"},
                            {"char": "😥", "desc": "失望得到宽慰的脸"},
                            {"char": "😮", "desc": "张着嘴"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😯", "desc": "安静的脸"},
                            {"char": "😪", "desc": "困"},
                            {"char": "😫", "desc": "疲惫"},
                            {"char": "😴", "desc": "熟睡"},
                            {"char": "😌", "desc": "安心"},
                            {"char": "😛", "desc": "吐舌头"},
                            {"char": "😜", "desc": "吐舌头，眨眼眼"},
                            {"char": "😝", "desc": "闭眼吐舌头"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😒", "desc": "垂头丧气"},
                            {"char": "😓", "desc": "冷汗"},
                            {"char": "😔", "desc": "沉思"},
                            {"char": "😕", "desc": "困惑"},
                            {"char": "😲", "desc": "惊讶"},
                            {"char": "😷", "desc": "戴口罩"},
                            {"char": "😖", "desc": "被打败"},
                            {"char": "😞", "desc": "失望"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😟", "desc": "忧伤"},
                            {"char": "😤", "desc": "面带胜利"},
                            {"char": "😢", "desc": "哭泣的脸"},
                            {"char": "😭", "desc": "大声哭泣的脸"},
                            {"char": "😦", "desc": "张嘴哭"},
                            {"char": "😧", "desc": "痛苦"},
                            {"char": "😨", "desc": "恐惧"},
                            {"char": "😬", "desc": "狰狞"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "😰", "desc": "淌冷汗"},
                            {"char": "😱", "desc": "尖叫恐惧"},
                            {"char": "😳", "desc": "红扑扑的脸蛋"},
                            {"char": "😵", "desc": "晕"},
                            {"char": "😡", "desc": "噘嘴"},
                            {"char": "😠", "desc": "愤怒"},
                            {"char": "😈", "desc": "长角的笑脸"},
                            {"char": "👿", "desc": "恶魔"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👹", "desc": "日本食人魔"},
                            {"char": "👺", "desc": "日本哥布林"},
                            {"char": "💀", "desc": "头骨"},
                            {"char": "☠", "desc": "骷髅头"},
                            {"char": "👻", "desc": "鬼"},
                            {"char": "👽", "desc": "外星异形"},
                        ]
                    },
                ],
            },
            {
                "name": "人物",
                "rows": [
                    {
                        "items": [
                            {"char": "👦", "desc": "男孩"},
                            {"char": "👧", "desc": "女孩"},
                            {"char": "👨", "desc": "男人"},
                            {"char": "👩", "desc": "女人"},
                            {"char": "👴", "desc": "老年男性"},
                            {"char": "👵", "desc": "老年女性"},
                            {"char": "👶", "desc": "宝宝"},
                            {"char": "👱", "desc": "金发男子"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👮", "desc": "警官"},
                            {"char": "👲", "desc": "戴瓜皮帽的男子"},
                            {"char": "👳", "desc": "戴头巾的男人"},
                            {"char": "👷", "desc": "建筑工人"},
                            {"char": "👸", "desc": "公主"},
                            {"char": "💂", "desc": "近卫兵"},
                            {"char": "🎅", "desc": "圣诞老人"},
                            {"char": "👰", "desc": "戴面纱的新娘"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👼", "desc": "宝贝天使"},
                            {"char": "💆", "desc": "面部按摩"},
                            {"char": "💇", "desc": "理发"},
                            {"char": "🙍", "desc": "皱眉"},
                            {"char": "🙎", "desc": "噘嘴"},
                            {"char": "🙅", "desc": "面对没有良好的姿态"},
                            {"char": "🙆", "desc": "面对"},
                            {"char": "O", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "K", "desc": "的手势"},
                            {"char": "💁", "desc": "服务台的人"},
                            {"char": "🙋", "desc": "快乐的人举起一只手"},
                            {"char": "🙇", "desc": "深鞠躬"},
                            {"char": "🙌", "desc": "举双手欢庆"},
                            {"char": "🙏", "desc": "双手合十"},
                            {"char": "👤", "desc": "胸围剪影"},
                            {"char": "👥", "desc": "在半身剪影"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚶", "desc": "行人"},
                            {"char": "🏃", "desc": "跑步者"},
                            {"char": "👯", "desc": "兔女郎"},
                            {"char": "💃", "desc": "舞蹈家"},
                            {"char": "👫", "desc": "男人和女人手牵着手"},
                            {"char": "👬", "desc": "两个男人牵手"},
                            {"char": "👭", "desc": "两个女人牵手"},
                            {"char": "💏", "desc": "吻"},
                        ]
                    },
                    {"items": [{"char": "💑", "desc": "夫妇重点"}, {"char": "👪", "desc": "家庭"}]},
                ],
            },
            {
                "name": "手部",
                "rows": [
                    {
                        "items": [
                            {"char": "💪", "desc": "二头肌"},
                            {"char": "👈", "desc": "指向左边的手指"},
                            {"char": "👉", "desc": "指向右边的手指"},
                            {"char": "👆", "desc": "指向上边的手指"},
                            {"char": "👇", "desc": "指向下边的手指"},
                            {"char": "✌", "desc": "胜利手势"},
                            {"char": "✋", "desc": "举手，手掌"},
                            {"char": "👌", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "O", "desc": ""},
                            {"char": "K", "desc": "手势"},
                            {"char": "👍", "desc": "大拇指，称赞"},
                            {"char": "👎", "desc": "大拇指朝下，鄙视"},
                            {"char": "✊", "desc": "举起拳头"},
                            {"char": "👊", "desc": "击拳"},
                            {"char": "👋", "desc": "挥手"},
                            {"char": "👏", "desc": "拍手，鼓掌"},
                        ]
                    },
                    {"items": [{"char": "👐", "desc": "张开的双手"}, {"char": "✍", "desc": "正在写字的手"}]},
                ],
            },
            {
                "name": "日常",
                "rows": [
                    {
                        "items": [
                            {"char": "👣", "desc": "足迹"},
                            {"char": "👀", "desc": "眼睛"},
                            {"char": "👂", "desc": "耳朵"},
                            {"char": "👃", "desc": "鼻子"},
                            {"char": "👅", "desc": "舌头"},
                            {"char": "👄", "desc": "嘴巴"},
                            {"char": "💋", "desc": "吻痕"},
                            {"char": "👓", "desc": "眼镜"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👔", "desc": "领带"},
                            {"char": "👕", "desc": ""},
                            {"char": "T", "desc": "恤"},
                            {"char": "👖", "desc": "牛仔裤"},
                            {"char": "👗", "desc": "连衣裙"},
                            {"char": "👘", "desc": "和服"},
                            {"char": "👙", "desc": "比基尼泳装"},
                            {"char": "👚", "desc": "女子服装"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👛", "desc": "钱包"},
                            {"char": "👜", "desc": "手提包"},
                            {"char": "👝", "desc": "包"},
                            {"char": "🎒", "desc": "书包"},
                            {"char": "💼", "desc": "公文包"},
                            {"char": "👞", "desc": "芒鞋"},
                            {"char": "👟", "desc": "运动鞋"},
                            {"char": "👠", "desc": "高跟鞋"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "👡", "desc": "女子凉鞋"},
                            {"char": "👢", "desc": "女子靴"},
                            {"char": "👑", "desc": "皇冠"},
                            {"char": "👒", "desc": "女性帽子"},
                            {"char": "🎩", "desc": "高帽"},
                            {"char": "🎓", "desc": "毕业帽"},
                            {"char": "💄", "desc": "口红"},
                            {"char": "💅", "desc": "指甲油"},
                        ]
                    },
                    {"items": [{"char": "💍", "desc": "钻戒"}, {"char": "🌂", "desc": "收拢的伞"}]},
                ],
            },
            {
                "name": "动物",
                "rows": [
                    {
                        "items": [
                            {"char": "🙈", "desc": "非礼勿视猴"},
                            {"char": "🙉", "desc": "非礼勿听猴"},
                            {"char": "🙊", "desc": "非礼勿言猴"},
                            {"char": "🐵", "desc": "猴"},
                            {"char": "🐒", "desc": "猴子"},
                            {"char": "🐶", "desc": "狗"},
                            {"char": "🐕", "desc": "狗"},
                            {"char": "🐩", "desc": "贵宾犬"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐺", "desc": "狼"},
                            {"char": "🐱", "desc": "猫"},
                            {"char": "😺", "desc": "微笑的猫"},
                            {"char": "😸", "desc": "笑嘻嘻的猫含笑的眼睛"},
                            {"char": "😹", "desc": "猫喜悦的泪水"},
                            {"char": "😻", "desc": "微笑的猫，心形眼睛"},
                            {"char": "😼", "desc": "苦笑的猫"},
                            {"char": "😽", "desc": "闭眼亲吻的猫"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🙀", "desc": "疲倦的猫"},
                            {"char": "😿", "desc": "哭泣的猫"},
                            {"char": "😾", "desc": "噘嘴的猫"},
                            {"char": "🐈", "desc": "猫"},
                            {"char": "🐯", "desc": "老虎"},
                            {"char": "🐅", "desc": "老虎"},
                            {"char": "🐆", "desc": "豹子"},
                            {"char": "🐴", "desc": "马"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐎", "desc": "马"},
                            {"char": "🐮", "desc": "牛"},
                            {"char": "🐂", "desc": "牛"},
                            {"char": "🐃", "desc": "水牛"},
                            {"char": "🐄", "desc": "牛"},
                            {"char": "🐷", "desc": "猪"},
                            {"char": "🐖", "desc": "猪"},
                            {"char": "🐗", "desc": "公猪"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐽", "desc": "猪鼻子"},
                            {"char": "🐏", "desc": "绵羊"},
                            {"char": "🐑", "desc": "羊"},
                            {"char": "🐐", "desc": "山羊"},
                            {"char": "🐪", "desc": "单峰骆驼"},
                            {"char": "🐫", "desc": "双峰驼"},
                            {"char": "🐘", "desc": "大象"},
                            {"char": "🐭", "desc": "老鼠"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐁", "desc": "老鼠"},
                            {"char": "🐀", "desc": "老鼠"},
                            {"char": "🐹", "desc": "仓鼠"},
                            {"char": "🐰", "desc": "兔子"},
                            {"char": "🐇", "desc": "兔子"},
                            {"char": "🐻", "desc": "熊"},
                            {"char": "🐨", "desc": "考拉"},
                            {"char": "🐼", "desc": "熊猫脸"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐾", "desc": "掌印"},
                            {"char": "🐔", "desc": "鸡"},
                            {"char": "🐓", "desc": "公鸡"},
                            {"char": "🐣", "desc": "刚出壳的小鸡"},
                            {"char": "🐤", "desc": "小鸡"},
                            {"char": "🐥", "desc": "小鸡"},
                            {"char": "🐦", "desc": "鸟"},
                            {"char": "🐧", "desc": "企鹅"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐸", "desc": "青蛙"},
                            {"char": "🐊", "desc": "鳄鱼"},
                            {"char": "🐢", "desc": "乌龟"},
                            {"char": "🐍", "desc": "蛇"},
                            {"char": "🐲", "desc": "龙"},
                            {"char": "🐉", "desc": "龙"},
                            {"char": "🐳", "desc": "鲸鱼喷水"},
                            {"char": "🐋", "desc": "鲸"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐬", "desc": "海豚"},
                            {"char": "🐟", "desc": "鱼"},
                            {"char": "🐠", "desc": "热带鱼"},
                            {"char": "🐡", "desc": "河豚"},
                            {"char": "🐙", "desc": "章鱼"},
                            {"char": "🐚", "desc": "螺"},
                            {"char": "🐌", "desc": "蜗牛"},
                            {"char": "🐛", "desc": "臭虫"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🐜", "desc": "蚂蚁"},
                            {"char": "🐝", "desc": "蜜蜂"},
                            {"char": "🐞", "desc": "瓢虫"},
                            {"char": "🦋", "desc": "蝴蝶"},
                        ]
                    },
                ],
            },
            {
                "name": "植物",
                "rows": [
                    {
                        "items": [
                            {"char": "💐", "desc": "花束"},
                            {"char": "🌸", "desc": "樱花"},
                            {"char": "💮", "desc": "白花"},
                            {"char": "🌹", "desc": "玫瑰"},
                            {"char": "🌺", "desc": "槿"},
                            {"char": "🌻", "desc": "向日葵"},
                            {"char": "🌼", "desc": "开花"},
                            {"char": "🌷", "desc": "郁金香"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🌱", "desc": "幼苗"},
                            {"char": "🌲", "desc": "长青树"},
                            {"char": "🌳", "desc": "落叶乔木"},
                            {"char": "🌴", "desc": "棕榈"},
                            {"char": "🌵", "desc": "仙人掌"},
                            {"char": "🌾", "desc": "水稻穗"},
                            {"char": "🌿", "desc": "草本植物"},
                            {"char": "☘", "desc": "三叶草"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍀", "desc": "四叶草"},
                            {"char": "🍁", "desc": "枫叶"},
                            {"char": "🍂", "desc": "落叶"},
                            {"char": "🍃", "desc": "叶子在风中飘落"},
                            {"char": "💐", "desc": "花束"},
                            {"char": "🌸", "desc": "樱花"},
                            {"char": "💮", "desc": "白花"},
                            {"char": "🌹", "desc": "玫瑰"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🌺", "desc": "槿"},
                            {"char": "🌻", "desc": "向日葵"},
                            {"char": "🌼", "desc": "开花"},
                            {"char": "🌷", "desc": "郁金香"},
                            {"char": "🌿", "desc": "枝叶"},
                            {"char": "🍀", "desc": "四叶草"},
                            {"char": "🍁", "desc": "枫叶"},
                            {"char": "🍂", "desc": "落叶"},
                        ]
                    },
                    {"items": [{"char": "🍃", "desc": "叶子在风中飘落"}, {"char": "☘", "desc": "三叶草(酢浆草)"}]},
                ],
            },
            {
                "name": "饮食",
                "rows": [
                    {
                        "items": [
                            {"char": "🍇", "desc": "葡萄"},
                            {"char": "🍈", "desc": "瓜"},
                            {"char": "🍉", "desc": "西瓜"},
                            {"char": "🍊", "desc": "柑橘"},
                            {"char": "🍋", "desc": "柠檬"},
                            {"char": "🍌", "desc": "香蕉"},
                            {"char": "🍍", "desc": "菠萝"},
                            {"char": "🍎", "desc": "红苹果"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍏", "desc": "青苹果"},
                            {"char": "🍐", "desc": "梨"},
                            {"char": "🍑", "desc": "桃子"},
                            {"char": "🍒", "desc": "樱桃"},
                            {"char": "🍓", "desc": "草莓"},
                            {"char": "🍅", "desc": "番茄"},
                            {"char": "🍆", "desc": "茄子"},
                            {"char": "🌽", "desc": "玉米"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍄", "desc": "蘑菇"},
                            {"char": "🌰", "desc": "板栗"},
                            {"char": "🍞", "desc": "面包"},
                            {"char": "🍖", "desc": "排骨"},
                            {"char": "🍗", "desc": "鸡腿"},
                            {"char": "🍔", "desc": "汉堡包"},
                            {"char": "🍟", "desc": "炸薯条"},
                            {"char": "🍕", "desc": "一片披萨"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍳", "desc": "煎鸡蛋"},
                            {"char": "🍲", "desc": "沙锅"},
                            {"char": "🍱", "desc": "便当盒"},
                            {"char": "🍘", "desc": "米果"},
                            {"char": "🍙", "desc": "饭团"},
                            {"char": "🍚", "desc": "熟米饭"},
                            {"char": "🍛", "desc": "咖喱饭"},
                            {"char": "🍜", "desc": "一碗热气腾腾的面条"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍝", "desc": "意大利面"},
                            {"char": "🍠", "desc": "烤地瓜"},
                            {"char": "🍢", "desc": "奥登"},
                            {"char": "🍣", "desc": "寿司"},
                            {"char": "🍤", "desc": "炒虾仁"},
                            {"char": "🍥", "desc": "螺旋图案的炸鱼饼"},
                            {"char": "🍡", "desc": "一串团子"},
                            {"char": "🍦", "desc": "软冰淇淋"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍧", "desc": "刨冰"},
                            {"char": "🍨", "desc": "冰淇淋"},
                            {"char": "🍩", "desc": "甜甜圈"},
                            {"char": "🍪", "desc": "曲奇饼"},
                            {"char": "🎂", "desc": "生日蛋糕"},
                            {"char": "🍰", "desc": "酥"},
                            {"char": "🍫", "desc": "巧克力"},
                            {"char": "🍬", "desc": "糖果"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍭", "desc": "棒棒糖"},
                            {"char": "🍮", "desc": "卡仕达酱"},
                            {"char": "🍯", "desc": "蜜罐"},
                            {"char": "🍼", "desc": "婴儿奶瓶"},
                            {"char": "☕", "desc": "热饮料"},
                            {"char": "🍵", "desc": "茶杯不带提手"},
                            {"char": "🍶", "desc": "清酒瓶子和杯子"},
                            {"char": "🍷", "desc": "红酒杯"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🍸", "desc": "鸡尾酒杯"},
                            {"char": "🍹", "desc": "果汁"},
                            {"char": "🍺", "desc": "啤酒杯"},
                            {"char": "🍻", "desc": "啤酒杯碰杯"},
                            {"char": "🍴", "desc": "刀叉"},
                        ]
                    },
                ],
            },
            {
                "name": "文体",
                "rows": [
                    {
                        "items": [
                            {"char": "🎪", "desc": "马戏团的帐篷"},
                            {"char": "🎭", "desc": "表演艺术"},
                            {"char": "🎨", "desc": "调色板"},
                            {"char": "🎰", "desc": "老虎机"},
                            {"char": "🚣", "desc": "划艇"},
                            {"char": "🛀", "desc": "浴缸里洗澡"},
                            {"char": "🎫", "desc": "票"},
                            {"char": "🏆", "desc": "奖杯"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⚽", "desc": "足球"},
                            {"char": "⚾", "desc": "棒球"},
                            {"char": "🏀", "desc": "篮球"},
                            {"char": "🏈", "desc": "美式足球"},
                            {"char": "🏉", "desc": "橄榄球"},
                            {"char": "🎾", "desc": "网球"},
                            {"char": "🎱", "desc": "台球"},
                            {"char": "🎳", "desc": "保龄球"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⛳", "desc": "旗洞"},
                            {"char": "🎣", "desc": "钓竿和鱼"},
                            {"char": "🎽", "desc": "运行衬衫搭配腰带"},
                            {"char": "🎿", "desc": "滑雪板和滑雪靴"},
                            {"char": "🏂", "desc": "滑雪板"},
                            {"char": "🏄", "desc": "冲浪"},
                            {"char": "🏇", "desc": "骑马"},
                            {"char": "🏊", "desc": "游泳"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚴", "desc": "骑自行车"},
                            {"char": "🚵", "desc": "山地自行车运动员"},
                            {"char": "🎯", "desc": "射中靶子"},
                            {"char": "🎮", "desc": "游戏手柄"},
                            {"char": "🎲", "desc": "骰子"},
                            {"char": "🎷", "desc": "萨克斯"},
                            {"char": "🎸", "desc": "吉他"},
                            {"char": "🎺", "desc": "喇叭"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🎻", "desc": "小提琴"},
                            {"char": "🎬", "desc": "场记板"},
                            {"char": "👾", "desc": "外星怪物"},
                        ]
                    },
                ],
            },
            {
                "name": "旅游",
                "rows": [
                    {
                        "items": [
                            {"char": "🌋", "desc": "火山"},
                            {"char": "🗻", "desc": "富士山"},
                            {"char": "🏠", "desc": "房屋建筑"},
                            {"char": "🏡", "desc": "房带花园"},
                            {"char": "🏢", "desc": "办公楼"},
                            {"char": "🏣", "desc": "日本邮局"},
                            {"char": "🏤", "desc": "欧洲邮政局"},
                            {"char": "🏥", "desc": "医院"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🏦", "desc": "银行"},
                            {"char": "🏨", "desc": "饭店"},
                            {"char": "🏩", "desc": "爱情酒店"},
                            {"char": "🏪", "desc": "便利店"},
                            {"char": "🏫", "desc": "学校"},
                            {"char": "🏬", "desc": "百货商店"},
                            {"char": "🏭", "desc": "工厂"},
                            {"char": "🏯", "desc": "日本城堡"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🏰", "desc": "欧洲古堡"},
                            {"char": "💒", "desc": "婚礼"},
                            {"char": "🗼", "desc": "东京塔"},
                            {"char": "🗽", "desc": "自由女神像"},
                            {"char": "⛪", "desc": "教堂"},
                            {"char": "⛲", "desc": "喷泉"},
                            {"char": "🌁", "desc": "雾"},
                            {"char": "🌃", "desc": "夜晚的星星"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🌆", "desc": "黄昏时的城市风光"},
                            {"char": "🌇", "desc": "日落建筑物"},
                            {"char": "🌉", "desc": "晚上的桥"},
                            {"char": "🌌", "desc": "银河"},
                            {"char": "🎠", "desc": "旋转木马"},
                            {"char": "🎡", "desc": "摩天轮"},
                            {"char": "🎢", "desc": "过山车"},
                            {"char": "🚂", "desc": "蒸汽机车"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚃", "desc": "有轨电车"},
                            {"char": "🚄", "desc": "高速火车"},
                            {"char": "🚅", "desc": "高速子弹头列车"},
                            {"char": "🚆", "desc": "火车"},
                            {"char": "🚇", "desc": "地铁"},
                            {"char": "🚈", "desc": "轻轨列车"},
                            {"char": "🚉", "desc": "火车站"},
                            {"char": "🚊", "desc": "电车"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚝", "desc": "单轨"},
                            {"char": "🚞", "desc": "山区铁路"},
                            {"char": "🚋", "desc": "电车"},
                            {"char": "🚌", "desc": "公交车"},
                            {"char": "🚍", "desc": "迎面而来的公交车"},
                            {"char": "🚎", "desc": "电车"},
                            {"char": "🚏", "desc": "公交车站"},
                            {"char": "🚐", "desc": "小巴"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚑", "desc": "救护车"},
                            {"char": "🚒", "desc": "消防车"},
                            {"char": "🚓", "desc": "警车"},
                            {"char": "🚔", "desc": "迎面而来的警车"},
                            {"char": "🚕", "desc": "出租车"},
                            {"char": "🚖", "desc": "迎面而来的出租车"},
                            {"char": "🚗", "desc": "汽车"},
                            {"char": "🚘", "desc": "迎面而来的汽车"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚚", "desc": "送货车"},
                            {"char": "🚛", "desc": "拖车"},
                            {"char": "🚜", "desc": "拖拉机"},
                            {"char": "🚲", "desc": "自行车"},
                            {"char": "⛽", "desc": "加油站"},
                            {"char": "🚨", "desc": "警车旋转灯"},
                            {"char": "🚥", "desc": "横向交通灯"},
                            {"char": "🚦", "desc": "垂直交通灯"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚧", "desc": "建筑符号"},
                            {"char": "⚓", "desc": "锚"},
                            {"char": "⛵", "desc": "帆船"},
                            {"char": "🚣", "desc": "划艇"},
                            {"char": "🚤", "desc": "快艇"},
                            {"char": "🚢", "desc": "船"},
                            {"char": "✈", "desc": "飞机"},
                            {"char": "💺", "desc": "座位"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚁", "desc": "直升机"},
                            {"char": "🚟", "desc": "高架铁路"},
                            {"char": "🚠", "desc": "缆车"},
                            {"char": "🚡", "desc": "空中缆车"},
                            {"char": "🚀", "desc": "火箭"},
                            {"char": "🎑", "desc": "赏月仪式"},
                            {"char": "🗿", "desc": "摩艾"},
                            {"char": "🛂", "desc": "护照控制"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🛃", "desc": "海关"},
                            {"char": "🛄", "desc": "行李认领"},
                            {"char": "🛅", "desc": "左行李"},
                        ]
                    },
                ],
            },
            {
                "name": "物品",
                "rows": [
                    {
                        "items": [
                            {"char": "💌", "desc": "情书"},
                            {"char": "💎", "desc": "宝石"},
                            {"char": "🔪", "desc": "厨房用刀"},
                            {"char": "💈", "desc": "理发店招牌"},
                            {"char": "🚪", "desc": "门"},
                            {"char": "🚽", "desc": "厕所"},
                            {"char": "🚿", "desc": "淋浴"},
                            {"char": "🛁", "desc": "浴缸"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⌛", "desc": "沙漏"},
                            {"char": "⏳", "desc": "沙流动的沙漏"},
                            {"char": "⌚", "desc": "表"},
                            {"char": "⏰", "desc": "闹钟"},
                            {"char": "🎈", "desc": "气球"},
                            {"char": "🎉", "desc": "派对彩带"},
                            {"char": "🎊", "desc": "五彩纸屑球"},
                            {"char": "🎎", "desc": "日本娃娃"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🎏", "desc": "鲤鱼旗"},
                            {"char": "🎐", "desc": "风铃"},
                            {"char": "🎀", "desc": "色带"},
                            {"char": "🎁", "desc": "包装好的礼物"},
                            {"char": "📯", "desc": "邮政号角"},
                            {"char": "📻", "desc": "收音机"},
                            {"char": "📱", "desc": "移动电话"},
                            {"char": "📲", "desc": "箭头指向左的手机"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "☎", "desc": "黑色电话"},
                            {"char": "📞", "desc": "电话话筒"},
                            {"char": "📟", "desc": "呼叫器"},
                            {"char": "📠", "desc": "传真机"},
                            {"char": "🔋", "desc": "电池"},
                            {"char": "🔌", "desc": "插头"},
                            {"char": "💻", "desc": "个人电脑"},
                            {"char": "💽", "desc": "迷你光碟"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💾", "desc": "软盘"},
                            {"char": "💿", "desc": "光盘"},
                            {"char": "📀", "desc": ""},
                            {"char": "D", "desc": ""},
                            {"char": "V", "desc": ""},
                            {"char": "D", "desc": ""},
                            {"char": "🎥", "desc": "摄像机"},
                            {"char": "📺", "desc": "电视"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📷", "desc": "相机"},
                            {"char": "📹", "desc": "录影机"},
                            {"char": "📼", "desc": "录像带"},
                            {"char": "🔍", "desc": "向左的放大镜"},
                            {"char": "🔎", "desc": "向右的放大镜"},
                            {"char": "🔬", "desc": "显微镜"},
                            {"char": "🔭", "desc": "望远镜"},
                            {"char": "📡", "desc": "卫星天线"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💡", "desc": "电灯泡"},
                            {"char": "🔦", "desc": "手电筒"},
                            {"char": "🏮", "desc": "居酒屋灯笼"},
                            {"char": "📔", "desc": "护套笔记本"},
                            {"char": "📕", "desc": "合上的书"},
                            {"char": "📖", "desc": "打开的书"},
                            {"char": "📗", "desc": "绿皮书"},
                            {"char": "📘", "desc": "蓝皮书"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📙", "desc": "黄皮书"},
                            {"char": "📚", "desc": "图书"},
                            {"char": "📓", "desc": "笔记本"},
                            {"char": "📃", "desc": "页面卷曲"},
                            {"char": "📜", "desc": "卷轴"},
                            {"char": "📄", "desc": "页面朝上"},
                            {"char": "📰", "desc": "报纸"},
                            {"char": "📑", "desc": "书签标签"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔖", "desc": "书签"},
                            {"char": "💰", "desc": "钱袋子"},
                            {"char": "💴", "desc": "日元"},
                            {"char": "💵", "desc": "美元"},
                            {"char": "💶", "desc": "欧元"},
                            {"char": "💷", "desc": "英镑"},
                            {"char": "💸", "desc": "带翅膀的钱"},
                            {"char": "💳", "desc": "信用卡"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "✉", "desc": "信封"},
                            {"char": "📧", "desc": "电子邮件符号"},
                            {"char": "📨", "desc": "新邮件"},
                            {"char": "📩", "desc": "箭头向下的信封"},
                            {"char": "📤", "desc": "发件箱托盘"},
                            {"char": "📥", "desc": "收件箱托盘"},
                            {"char": "📦", "desc": "包裹"},
                            {"char": "📫", "desc": "标志上位的关闭邮箱"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📪", "desc": "标志下位的关闭邮箱"},
                            {"char": "📬", "desc": "标志上位的打开邮箱"},
                            {"char": "📭", "desc": "标志下位的打开邮箱"},
                            {"char": "📮", "desc": "邮箱"},
                            {"char": "✏", "desc": "铅笔"},
                            {"char": "✒", "desc": "黑色的笔尖"},
                            {"char": "📝", "desc": "备忘录"},
                            {"char": "📁", "desc": "文件夹"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📂", "desc": "打开的文件夹"},
                            {"char": "📅", "desc": "日历"},
                            {"char": "📆", "desc": "撕下的日历"},
                            {"char": "📇", "desc": "证指数"},
                            {"char": "📈", "desc": "向上趋势的图"},
                            {"char": "📉", "desc": "向下趋势的图"},
                            {"char": "📊", "desc": "条形图"},
                            {"char": "📋", "desc": "剪贴板"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📌", "desc": "图钉"},
                            {"char": "📍", "desc": "圆图钉"},
                            {"char": "📎", "desc": "回形针"},
                            {"char": "📏", "desc": "直尺"},
                            {"char": "📐", "desc": "三角尺"},
                            {"char": "✂", "desc": "黑色剪刀"},
                            {"char": "🔒", "desc": "锁"},
                            {"char": "🔓", "desc": "打开的锁"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔏", "desc": "锁着的锁和钢笔"},
                            {"char": "🔐", "desc": "锁着的锁和钥匙"},
                            {"char": "🔑", "desc": "钥匙"},
                            {"char": "🔨", "desc": "锤子"},
                            {"char": "🔫", "desc": "手枪"},
                            {"char": "🔧", "desc": "扳手"},
                            {"char": "🔩", "desc": "螺母和螺栓"},
                            {"char": "🔗", "desc": "链接符号"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💉", "desc": "注射器"},
                            {"char": "💊", "desc": "胶囊"},
                            {"char": "🚬", "desc": "吸烟标志"},
                            {"char": "🗿", "desc": "摩艾"},
                            {"char": "🔮", "desc": "水晶球"},
                            {"char": "🚩", "desc": "向后的三角旗"},
                            {"char": "🎌", "desc": "交叉标志"},
                            {"char": "💦", "desc": "汗水飞溅符号"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💨", "desc": "猛冲"},
                            {"char": "💣", "desc": "炸弹"},
                            {"char": "💩", "desc": "一坨翔"},
                        ]
                    },
                ],
            },
            {
                "name": "时钟",
                "rows": [
                    {
                        "items": [
                            {"char": "🕛", "desc": "十二点"},
                            {"char": "🕧", "desc": "十二点半"},
                            {"char": "🕐", "desc": "一点钟"},
                            {"char": "🕜", "desc": "一点半"},
                            {"char": "🕑", "desc": "两点"},
                            {"char": "🕝", "desc": "两点半"},
                            {"char": "🕒", "desc": "三点钟"},
                            {"char": "🕞", "desc": "三点半"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🕓", "desc": "四点钟"},
                            {"char": "🕟", "desc": "四点半"},
                            {"char": "🕔", "desc": "五时"},
                            {"char": "🕠", "desc": "五点半"},
                            {"char": "🕕", "desc": "六点"},
                            {"char": "🕡", "desc": "六点半"},
                            {"char": "🕖", "desc": "七点"},
                            {"char": "🕢", "desc": "七点半"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🕗", "desc": "八点"},
                            {"char": "🕣", "desc": "八点半"},
                            {"char": "🕘", "desc": "九点钟"},
                            {"char": "🕤", "desc": "九点半"},
                            {"char": "🕙", "desc": "的十点"},
                            {"char": "🕥", "desc": "十点半"},
                            {"char": "🕚", "desc": "十一点"},
                            {"char": "🕦", "desc": "十一点半"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⌛", "desc": "沙漏"},
                            {"char": "⏳", "desc": "沙流动的沙漏"},
                            {"char": "⌚", "desc": "表"},
                            {"char": "⏰", "desc": "闹钟"},
                            {"char": "⏱", "desc": "跑表"},
                            {"char": "⏲", "desc": "定时器时钟"},
                            {"char": "🕰", "desc": "壁炉钟"},
                        ]
                    },
                ],
            },
            {
                "name": "心形",
                "rows": [
                    {
                        "items": [
                            {"char": "💘", "desc": "丘比特之箭射中心"},
                            {"char": "❤", "desc": "心"},
                            {"char": "💓", "desc": "跳动的心"},
                            {"char": "💔", "desc": "破碎的心"},
                            {"char": "💕", "desc": "两颗心"},
                            {"char": "💖", "desc": "闪光的心"},
                            {"char": "💗", "desc": "成长的心"},
                            {"char": "💙", "desc": "蓝色心"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💚", "desc": "绿色心"},
                            {"char": "💛", "desc": "黄色心"},
                            {"char": "💜", "desc": "紫色心"},
                            {"char": "💝", "desc": "扎丝带的心形礼盒"},
                            {"char": "💞", "desc": "旋转心"},
                            {"char": "💟", "desc": "心形装饰"},
                            {"char": "❣", "desc": "心情沉重感叹号饰品"},
                        ]
                    },
                ],
            },
            {
                "name": "月亮",
                "rows": [
                    {
                        "items": [
                            {"char": "🌑", "desc": "新月符号"},
                            {"char": "🌒", "desc": "娥眉月符号"},
                            {"char": "🌓", "desc": "上弦月符号"},
                            {"char": "🌔", "desc": "残月符号"},
                            {"char": "🌕", "desc": "满月符号"},
                            {"char": "🌖", "desc": "残月符号"},
                            {"char": "🌗", "desc": "下弦月符号"},
                            {"char": "🌘", "desc": "残月符号"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🌙", "desc": "月牙儿"},
                            {"char": "🌚", "desc": "新月人脸"},
                            {"char": "🌛", "desc": "上弦月人脸"},
                            {"char": "🌜", "desc": "下弦月人脸"},
                            {"char": "🌝", "desc": "圆月人脸"},
                        ]
                    },
                ],
            },
            {
                "name": "办公",
                "rows": [
                    {
                        "items": [
                            {"char": "📱", "desc": "移动电话"},
                            {"char": "📲", "desc": "箭头指向左的手机"},
                            {"char": "☎", "desc": "电话机"},
                            {"char": "📞", "desc": "电话话筒"},
                            {"char": "📟", "desc": "传呼机"},
                            {"char": "📠", "desc": "传真机"},
                            {"char": "🔋", "desc": "电池"},
                            {"char": "🔌", "desc": "插头"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💻", "desc": "个人电脑"},
                            {"char": "💽", "desc": "迷你光盘"},
                            {"char": "💾", "desc": "软盘"},
                            {"char": "💿", "desc": "光盘"},
                            {"char": "📀", "desc": ""},
                            {"char": "D", "desc": ""},
                            {"char": "V", "desc": ""},
                            {"char": "D", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🎥", "desc": "摄像机"},
                            {"char": "📺", "desc": "电视"},
                            {"char": "📷", "desc": "相机"},
                            {"char": "📹", "desc": "录影机"},
                            {"char": "📼", "desc": "录像带"},
                            {"char": "🔍", "desc": "向左的放大镜"},
                            {"char": "🔎", "desc": "向右的放大镜"},
                            {"char": "🔬", "desc": "显微镜"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔭", "desc": "望远镜"},
                            {"char": "📡", "desc": "卫星天线"},
                            {"char": "📔", "desc": "护套笔记本"},
                            {"char": "📕", "desc": "合上的书"},
                            {"char": "📖", "desc": "打开的书"},
                            {"char": "📗", "desc": "绿皮书"},
                            {"char": "📘", "desc": "蓝皮书"},
                            {"char": "📙", "desc": "黄皮书"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📚", "desc": "图书"},
                            {"char": "📓", "desc": "笔记本"},
                            {"char": "📃", "desc": "页面卷曲"},
                            {"char": "📜", "desc": "卷轴"},
                            {"char": "📄", "desc": "页面朝上"},
                            {"char": "📰", "desc": "报纸"},
                            {"char": "📑", "desc": "书签标签"},
                            {"char": "🔖", "desc": "书签"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💳", "desc": "信用卡"},
                            {"char": "✉", "desc": "信封"},
                            {"char": "📧", "desc": "电子邮件符号"},
                            {"char": "📨", "desc": "新邮件"},
                            {"char": "📩", "desc": "箭头向下的信封"},
                            {"char": "📤", "desc": "发件箱托盘"},
                            {"char": "📥", "desc": "收件箱托盘"},
                            {"char": "📦", "desc": "包裹"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📫", "desc": "标志上位的关闭邮箱"},
                            {"char": "📪", "desc": "标志下位的关闭邮箱"},
                            {"char": "📬", "desc": "标志上位的打开邮箱"},
                            {"char": "📭", "desc": "标志下位的打开邮箱"},
                            {"char": "📮", "desc": "邮箱"},
                            {"char": "✏", "desc": "铅笔"},
                            {"char": "✒", "desc": "黑色的笔尖"},
                            {"char": "📝", "desc": "备忘录"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📁", "desc": "文件夹"},
                            {"char": "📂", "desc": "打开的文件夹"},
                            {"char": "📅", "desc": "日历"},
                            {"char": "📆", "desc": "撕下的日历"},
                            {"char": "📇", "desc": "证指数"},
                            {"char": "📈", "desc": "向上趋势的图"},
                            {"char": "📉", "desc": "向下趋势的图"},
                            {"char": "📊", "desc": "条形图"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "📋", "desc": "剪贴板"},
                            {"char": "📌", "desc": "图钉"},
                            {"char": "📍", "desc": "圆图钉"},
                            {"char": "📎", "desc": "回形针"},
                            {"char": "📏", "desc": "直尺"},
                            {"char": "📐", "desc": "三角尺"},
                            {"char": "✂", "desc": "黑色剪刀"},
                            {"char": "🔒", "desc": "锁"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔓", "desc": "打开的锁"},
                            {"char": "🔏", "desc": "锁着的锁和钢笔"},
                            {"char": "🔐", "desc": "锁着的锁和钥匙"},
                            {"char": "🔑", "desc": "钥匙"},
                        ]
                    },
                ],
            },
            {
                "name": "箭头",
                "rows": [
                    {
                        "items": [
                            {"char": "⬆", "desc": "向上箭头"},
                            {"char": "↗", "desc": "向右上箭头"},
                            {"char": "➡", "desc": "向右箭头"},
                            {"char": "↘", "desc": "向右下箭头"},
                            {"char": "⬇", "desc": "向下箭头"},
                            {"char": "↙", "desc": "向左下箭头"},
                            {"char": "⬅", "desc": "向左箭头"},
                            {"char": "↖", "desc": "向左上箭头"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "↕", "desc": "上下箭头"},
                            {"char": "↔", "desc": "左右箭头"},
                            {"char": "↩", "desc": "弯曲的向左箭头"},
                            {"char": "↪", "desc": "弯曲的向右箭头"},
                            {"char": "⤴", "desc": "向右往上弯的箭头"},
                            {"char": "⤵", "desc": "向左往下弯的箭头"},
                            {"char": "🔃", "desc": "首尾相接的圆形顺时针箭头"},
                            {"char": "🔄", "desc": "首尾相接的圆形逆时针箭头"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔙", "desc": "向左的返回箭头"},
                            {"char": "🔚", "desc": "向左的终点箭头"},
                            {"char": "🔛", "desc": "继续感叹号左右箭头"},
                            {"char": "🔜", "desc": "快速右箭头"},
                            {"char": "🔝", "desc": "顶部向上箭头"},
                            {"char": "🔀", "desc": "交叉的箭头，随机播放"},
                            {"char": "🔁", "desc": "顺时针箭头，顺序播放"},
                            {"char": "🔂", "desc": "顺时针箭头，顺序播放一次"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "▶", "desc": "向右的三角，播放"},
                            {"char": "⏩", "desc": "向右的双三角，快进"},
                            {"char": "◀", "desc": "向左的三角"},
                            {"char": "⏪", "desc": "向左的双三角，倒带"},
                            {"char": "🔼", "desc": "向上的小三角形"},
                            {"char": "⏫", "desc": "向上的双三角"},
                            {"char": "🔽", "desc": "向下的小三角形"},
                            {"char": "⏬", "desc": "向下的双三角"},
                        ]
                    },
                ],
            },
            {
                "name": "标志",
                "rows": [
                    {
                        "items": [
                            {"char": "♻", "desc": "可回收标志"},
                            {"char": "🏧", "desc": "自动取款机"},
                            {"char": "🚮", "desc": "垃圾箱"},
                            {"char": "🚰", "desc": "饮用水符号"},
                            {"char": "♿", "desc": "轮椅符号"},
                            {"char": "🚹", "desc": "男,男卫生间"},
                            {"char": "🚺", "desc": "女,女卫生间"},
                            {"char": "🚻", "desc": "卫生间"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚼", "desc": "婴儿符号"},
                            {"char": "🚾", "desc": "洗手间"},
                            {"char": "⚠", "desc": "警告牌"},
                            {"char": "🚸", "desc": "儿童通道"},
                            {"char": "⛔", "desc": "禁止入内"},
                            {"char": "🚫", "desc": "禁止进入标志"},
                            {"char": "🚳", "desc": "自行车禁行"},
                            {"char": "🚭", "desc": "禁止吸烟标志"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚯", "desc": "不乱扔垃圾符号"},
                            {"char": "🚱", "desc": "非饮用水符号"},
                            {"char": "🚷", "desc": "行人禁止通行"},
                            {"char": "🔞", "desc": "未满"},
                            {"char": "1", "desc": ""},
                            {"char": "8", "desc": "岁不得进入"},
                            {"char": "💈", "desc": "理发店招牌"},
                        ]
                    },
                ],
            },
            {
                "name": "交通",
                "rows": [
                    {
                        "items": [
                            {"char": "🚂", "desc": "蒸汽机车"},
                            {"char": "🚃", "desc": "有轨电车"},
                            {"char": "🚄", "desc": "高速火车"},
                            {"char": "🚅", "desc": "高速子弹头列车"},
                            {"char": "🚆", "desc": "火车"},
                            {"char": "🚇", "desc": "地铁"},
                            {"char": "🚈", "desc": "轻轨列车"},
                            {"char": "🚉", "desc": "火车站"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚊", "desc": "电车"},
                            {"char": "🚝", "desc": "单轨"},
                            {"char": "🚞", "desc": "山区铁路"},
                            {"char": "🚋", "desc": "电车"},
                            {"char": "🚌", "desc": "公交车"},
                            {"char": "🚍", "desc": "迎面而来的公交车"},
                            {"char": "🚎", "desc": "电车"},
                            {"char": "🚏", "desc": "公交车站"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚐", "desc": "小巴"},
                            {"char": "🚑", "desc": "救护车"},
                            {"char": "🚒", "desc": "消防车"},
                            {"char": "🚓", "desc": "警车"},
                            {"char": "🚔", "desc": "迎面而来的警车"},
                            {"char": "🚕", "desc": "出租车"},
                            {"char": "🚖", "desc": "迎面而来的出租车"},
                            {"char": "🚗", "desc": "汽车"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚘", "desc": "迎面而来的汽车"},
                            {"char": "🚚", "desc": "送货车"},
                            {"char": "🚛", "desc": "拖车"},
                            {"char": "🚜", "desc": "拖拉机"},
                            {"char": "🚲", "desc": "自行车"},
                            {"char": "⛽", "desc": "加油站"},
                            {"char": "🚨", "desc": "警车旋转灯"},
                            {"char": "🚥", "desc": "横向交通灯"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🚦", "desc": "垂直交通灯"},
                            {"char": "🚧", "desc": "道路施工"},
                            {"char": "⚓", "desc": "锚"},
                            {"char": "⛵", "desc": "帆船"},
                            {"char": "🚣", "desc": "划艇"},
                            {"char": "🚤", "desc": "快艇"},
                            {"char": "🚢", "desc": "船"},
                            {"char": "✈", "desc": "飞机"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💺", "desc": "座位"},
                            {"char": "🚁", "desc": "直升机"},
                            {"char": "🚟", "desc": "高架铁路"},
                            {"char": "🚠", "desc": "缆车"},
                            {"char": "🚡", "desc": "空中缆车"},
                            {"char": "🚀", "desc": "火箭"},
                        ]
                    },
                ],
            },
            {
                "name": "建筑",
                "rows": [
                    {
                        "items": [
                            {"char": "🏠", "desc": "房屋建筑"},
                            {"char": "🏡", "desc": "房带花园"},
                            {"char": "🏢", "desc": "办公楼"},
                            {"char": "🏣", "desc": "日本邮局"},
                            {"char": "🏤", "desc": "欧洲邮政局"},
                            {"char": "🏥", "desc": "医院"},
                            {"char": "🏦", "desc": "银行"},
                            {"char": "🏨", "desc": "饭店"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🏩", "desc": "爱情酒店"},
                            {"char": "🏪", "desc": "便利店"},
                            {"char": "🏫", "desc": "学校"},
                            {"char": "🏬", "desc": "百货商店"},
                            {"char": "🏭", "desc": "工厂"},
                            {"char": "🏯", "desc": "日本城堡"},
                            {"char": "🏰", "desc": "欧洲古堡"},
                            {"char": "💒", "desc": "举行婚礼的教堂"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🗼", "desc": "东京塔"},
                            {"char": "🗽", "desc": "自由女神像"},
                            {"char": "⛪", "desc": "教堂"},
                            {"char": "🌆", "desc": "黄昏时的城市风光"},
                            {"char": "🌇", "desc": "日落建筑物"},
                            {"char": "🌉", "desc": "晚上的桥"},
                        ]
                    },
                ],
            },
            {
                "name": "货币",
                "rows": [
                    {
                        "items": [
                            {"char": "💴", "desc": "日元"},
                            {"char": "💵", "desc": "美元"},
                            {"char": "💶", "desc": "欧元"},
                            {"char": "💷", "desc": "英镑"},
                            {"char": "💰", "desc": "钱袋子"},
                            {"char": "💸", "desc": "带翅膀的钱"},
                            {"char": "💳", "desc": "信用卡"},
                        ]
                    }
                ],
            },
            {
                "name": "图形",
                "rows": [
                    {
                        "items": [
                            {"char": "♠", "desc": "黑桃"},
                            {"char": "♥", "desc": "红心"},
                            {"char": "♦", "desc": "黑桃"},
                            {"char": "♣", "desc": "梅花"},
                            {"char": "🀄", "desc": "麻将牌红中"},
                            {"char": "🎴", "desc": "花扑克牌"},
                            {"char": "🔇", "desc": "关闭扬声器"},
                            {"char": "🔈", "desc": "扬声器"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔉", "desc": "一声波音箱"},
                            {"char": "🔊", "desc": "三声波音箱"},
                            {"char": "📢", "desc": "喇叭"},
                            {"char": "📣", "desc": "助威喇叭"},
                            {"char": "📯", "desc": "邮政号角"},
                            {"char": "💤", "desc": "睡觉符号"},
                            {"char": "💢", "desc": "愤怒符号"},
                            {"char": "💬", "desc": "语音气球"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "💭", "desc": "思想气球"},
                            {"char": "💮", "desc": "白花"},
                            {"char": "♨", "desc": "温泉"},
                            {"char": "🌀", "desc": "飓风"},
                            {"char": "🔔", "desc": "钟"},
                            {"char": "🔕", "desc": "关闭的钟"},
                            {"char": "✡", "desc": "大卫之星"},
                            {"char": "✝", "desc": "拉丁十字形"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔯", "desc": "中间有点的六角星"},
                            {"char": "📛", "desc": "姓名卡"},
                            {"char": "🔰", "desc": "日本新手司机标志"},
                            {"char": "🔱", "desc": "三叉戟符号"},
                            {"char": "⭕", "desc": "加粗圆圈"},
                            {"char": "✅", "desc": "白色加粗对勾"},
                            {"char": "☑", "desc": "带对勾的方框"},
                            {"char": "✔", "desc": "黑色加粗对勾"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "✖", "desc": "黑色加粗叉(乘号)"},
                            {"char": "❌", "desc": "乘号"},
                            {"char": "❎", "desc": "带叉的黑方框"},
                            {"char": "➕", "desc": "粗加号"},
                            {"char": "➖", "desc": "粗减号"},
                            {"char": "➗", "desc": "粗除号"},
                            {"char": "➰", "desc": "一个绳圈"},
                            {"char": "➿", "desc": "两个绳圈"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "〽", "desc": "日本音乐中的交替标记"},
                            {"char": "✳", "desc": "八条线组成的星号"},
                            {"char": "✴", "desc": "八个箭头组成的星号"},
                            {"char": "❇", "desc": "星号"},
                            {"char": "‼", "desc": "双感叹号"},
                            {"char": "⁉", "desc": "感叹号问号"},
                            {"char": "❓", "desc": "黑色问号"},
                            {"char": "❔", "desc": "白色问号"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "❕", "desc": "白色感叹号"},
                            {"char": "❗", "desc": "黑色感叹号"},
                            {"char": "©", "desc": "版权符号"},
                            {"char": "®", "desc": "注册符号"},
                            {"char": "™", "desc": "商标符号"},
                            {"char": "🎦", "desc": "电影"},
                            {"char": "🔅", "desc": "低亮度符号"},
                            {"char": "🔆", "desc": "高亮度符号#️"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⃣", "desc": "键帽符号#"},
                            {"char": "0", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "0", "desc": ""},
                            {"char": "1", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "1", "desc": ""},
                            {"char": "2", "desc": "️"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "2", "desc": ""},
                            {"char": "3", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "3", "desc": ""},
                            {"char": "4", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "4", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "5", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "5", "desc": ""},
                            {"char": "6", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "6", "desc": ""},
                            {"char": "7", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "7", "desc": ""},
                            {"char": "8", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "8", "desc": ""},
                            {"char": "9", "desc": "️"},
                            {"char": "⃣", "desc": "键帽数字"},
                            {"char": "9", "desc": ""},
                            {"char": "🔟", "desc": "键帽数字"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "1", "desc": ""},
                            {"char": "0", "desc": ""},
                            {"char": "💯", "desc": "一百分符号"},
                            {"char": "🔠", "desc": "输入符号拉丁大写字母"},
                            {"char": "🔡", "desc": "输入符号拉丁小写字母"},
                            {"char": "🔢", "desc": "输入数字"},
                            {"char": "🔣", "desc": "输入符号"},
                            {"char": "🔤", "desc": "输入拉丁字母"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🅰", "desc": "带黑色方块的字母"},
                            {"char": "A", "desc": ""},
                            {"char": "🆎", "desc": "带黑色方块的字母"},
                            {"char": "A", "desc": ""},
                            {"char": "B", "desc": ""},
                            {"char": "🅱", "desc": "带黑色方块的字母"},
                            {"char": "B", "desc": ""},
                            {"char": "🆑", "desc": "带方框的字母"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "C", "desc": ""},
                            {"char": "L", "desc": "，清空"},
                            {"char": "🆒", "desc": "带方框"},
                            {"char": "C", "desc": ""},
                            {"char": "O", "desc": ""},
                            {"char": "O", "desc": ""},
                            {"char": "L", "desc": ""},
                            {"char": "🆓", "desc": "带方框的"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "F", "desc": ""},
                            {"char": "R", "desc": ""},
                            {"char": "E", "desc": ""},
                            {"char": "E", "desc": ""},
                            {"char": "ℹ", "desc": "信息来源"},
                            {"char": "🆔", "desc": "带方框的"},
                            {"char": "I", "desc": ""},
                            {"char": "D", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "Ⓜ", "desc": "带圆圈的字母"},
                            {"char": "M", "desc": ""},
                            {"char": "🆕", "desc": "带方框的"},
                            {"char": "N", "desc": ""},
                            {"char": "E", "desc": ""},
                            {"char": "W", "desc": ""},
                            {"char": "🆖", "desc": "带方框的"},
                            {"char": "N", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "G", "desc": ""},
                            {"char": "🅾", "desc": "带黑色方框的字母"},
                            {"char": "O", "desc": ""},
                            {"char": "🆗", "desc": "带方框的"},
                            {"char": "O", "desc": ""},
                            {"char": "K", "desc": "的方框"},
                            {"char": "🅿", "desc": "带黑色方框的字母"},
                            {"char": "P", "desc": ""},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🆘", "desc": "带方框的"},
                            {"char": "S", "desc": ""},
                            {"char": "O", "desc": ""},
                            {"char": "S", "desc": ""},
                            {"char": "🆙", "desc": "带方框的"},
                            {"char": "U", "desc": ""},
                            {"char": "P", "desc": "!"},
                            {"char": "🆚", "desc": "带方框的"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "V", "desc": ""},
                            {"char": "S", "desc": ""},
                            {"char": "🈁", "desc": "带方框的ココ，这里"},
                            {"char": "🈂", "desc": "带方框的サ，免费"},
                            {"char": "🈷", "desc": "带方框的月"},
                            {"char": "🈶", "desc": "带方框的有"},
                            {"char": "🈯", "desc": "带方框的指"},
                            {"char": "🉐", "desc": "带圆圈的得，日语中便宜货"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🈹", "desc": "带方框的割，日语中降价"},
                            {"char": "🈚", "desc": "带方框的无"},
                            {"char": "🈲", "desc": "带方框的禁"},
                            {"char": "🉑", "desc": "带圆圈的可"},
                            {"char": "🈸", "desc": "带方框的申"},
                            {"char": "🈴", "desc": "带方框的合"},
                            {"char": "🈳", "desc": "带方框的空"},
                            {"char": "㊗", "desc": "带圆圈的祝"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "㊙", "desc": "带圆圈的秘"},
                            {"char": "🈺", "desc": "带方框的营"},
                            {"char": "🈵", "desc": "带方框的满"},
                            {"char": "▪", "desc": "黑色小方块"},
                            {"char": "▫", "desc": "白色的小方块"},
                            {"char": "◻", "desc": "白色中型方块"},
                            {"char": "◼", "desc": "黑色中方块"},
                            {"char": "◽", "desc": "白中小方块"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "◾", "desc": "黑色中小方块"},
                            {"char": "⬛", "desc": "黑色大方块"},
                            {"char": "⬜", "desc": "白色大方块"},
                            {"char": "🔶", "desc": "橙色大菱形"},
                            {"char": "🔷", "desc": "蓝色大菱形"},
                            {"char": "🔸", "desc": "橙色小菱形"},
                            {"char": "🔹", "desc": "蓝色小菱形"},
                            {"char": "🔺", "desc": "向上的三角"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔻", "desc": "向下的三角"},
                            {"char": "💠", "desc": "里面有圆点的菱形"},
                            {"char": "🔲", "desc": "黑色方形按钮"},
                            {"char": "🔳", "desc": "白色方形按钮"},
                            {"char": "⚪", "desc": "白色中等圆圈"},
                            {"char": "⚫", "desc": "黑色中等圆圈"},
                            {"char": "🔴", "desc": "红色的大圆圈"},
                            {"char": "🔵", "desc": "蓝色的大圆圈"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🔀", "desc": "交叉的箭头，随机播放"},
                            {"char": "🔁", "desc": "顺时针箭头，顺序播放"},
                            {"char": "🔂", "desc": "顺时针箭头，顺序播放一次"},
                            {"char": "▶", "desc": "向右的三角，播放"},
                            {"char": "⏩", "desc": "向右的双三角，快进"},
                            {"char": "◀", "desc": "向左的三角"},
                            {"char": "⏪", "desc": "向左的双三角，倒带"},
                            {"char": "🔼", "desc": "向上的小三角形"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "⏫", "desc": "向上的双三角"},
                            {"char": "🔽", "desc": "向下的小三角形"},
                            {"char": "⏬", "desc": "向下的双三角"},
                            {"char": "⏹", "desc": "黑色方框，停止"},
                        ]
                    },
                ],
            },
            {
                "name": "星座",
                "rows": [
                    {
                        "items": [
                            {"char": "♈", "desc": "白羊座"},
                            {"char": "♉", "desc": "金牛座"},
                            {"char": "♊", "desc": "双子座"},
                            {"char": "♋", "desc": "巨蟹座"},
                            {"char": "♌", "desc": "狮子座"},
                            {"char": "♍", "desc": "处女座"},
                            {"char": "♎", "desc": "天秤座"},
                            {"char": "♏", "desc": "天蝎座"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "♐", "desc": "射手座"},
                            {"char": "♑", "desc": "摩羯座"},
                            {"char": "♒", "desc": "水瓶座"},
                            {"char": "♓", "desc": "双鱼座"},
                            {"char": "⛎", "desc": "蛇夫座"},
                        ]
                    },
                ],
            },
            {
                "name": "自然",
                "rows": [
                    {
                        "items": [
                            {"char": "🌍", "desc": "地球欧洲-非洲"},
                            {"char": "🌎", "desc": "地球美洲"},
                            {"char": "🌏", "desc": "地球亚洲-澳洲"},
                            {"char": "🌐", "desc": "地球仪经络"},
                            {"char": "🌑", "desc": "新月符号"},
                            {"char": "🌒", "desc": "娥眉月符号"},
                            {"char": "🌓", "desc": "上弦月符号"},
                            {"char": "🌔", "desc": "残月符号"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "🌕", "desc": "满月符号"},
                            {"char": "🌖", "desc": "残月符号"},
                            {"char": "🌗", "desc": "下弦月符号"},
                            {"char": "🌘", "desc": "残月符号"},
                            {"char": "🌙", "desc": "月牙儿"},
                            {"char": "🌚", "desc": "新月人脸"},
                            {"char": "🌛", "desc": "上弦月人脸"},
                            {"char": "🌜", "desc": "下弦月人脸"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "☀", "desc": "太阳光芒四射"},
                            {"char": "🌝", "desc": "圆月人脸"},
                            {"char": "🌞", "desc": "太阳人脸"},
                            {"char": "⭐", "desc": "星星，五角星"},
                            {"char": "🌟", "desc": "发光的星星"},
                            {"char": "🌠", "desc": "彗星"},
                            {"char": "☁", "desc": "云"},
                            {"char": "⛅", "desc": "多云"},
                        ]
                    },
                    {
                        "items": [
                            {"char": "☔", "desc": "雨点落在伞上"},
                            {"char": "⚡", "desc": "雷电"},
                            {"char": "❄", "desc": "雪花"},
                            {"char": "🔥", "desc": "火"},
                            {"char": "💧", "desc": "水滴"},
                            {"char": "🌊", "desc": "水波"},
                        ]
                    },
                ],
            },
        ]
        return emoji_cats

    def load_emoji_category(self):
        """Load emoji categories from pre-parsed data"""
        try:
            emoji_cats = self.get_emoji_cats()
            slint_cats = []
            for cat in emoji_cats:
                rows = []
                for row in cat["rows"]:
                    items_model = slint.ListModel(row["items"])
                    rows.append({"items": items_model})
                rows_model = slint.ListModel(rows)
                slint_cats.append({"name": cat["name"], "rows": rows_model})
            return slint_cats
        except Exception as e:
            app_logger.exception(f"Failed to load emojis: {e}")
            return []
