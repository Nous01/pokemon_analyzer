import os
import pandas as pd
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

TYPE_CN = {
    'normal': '一般', 'fire': '火', 'water': '水', 'electric': '电',
    'grass': '草', 'ice': '冰', 'fighting': '格斗', 'poison': '毒',
    'ground': '地面', 'flying': '飞行', 'psychic': '超能力', 'bug': '虫',
    'rock': '岩石', 'ghost': '幽灵', 'dragon': '龙', 'dark': '恶',
    'steel': '钢', 'fairy': '妖精', 'none': '无'
}

POKEMON_CN_MAP = {
    'bulbasaur': '妙蛙种子', 'ivysaur': '妙蛙草', 'venusaur': '妙蛙花',
    'charmander': '小火龙', 'charmeleon': '火恐龙', 'charizard': '喷火龙',
    'squirtle': '杰尼龟', 'wartortle': '卡咪龟', 'blastoise': '水箭龟',
    'pikachu': '皮卡丘', 'raichu': '雷丘',
    'meowth': '喵喵', 'persian': '猫老大',
    'machop': '腕力', 'machoke': '豪力', 'machamp': '怪力',
    'geodude': '小拳石', 'graveler': '隆隆石', 'golem': '隆隆岩',
    'gastly': '鬼斯', 'haunter': '鬼斯通', 'gengar': '耿鬼',
    'magikarp': '鲤鱼王', 'gyarados': '暴鲤龙',
    'lapras': '拉普拉斯',
    'eevee': '伊布', 'vaporeon': '水伊布', 'jolteon': '雷伊布', 'flareon': '火伊布',
    'snorlax': '卡比兽',
    'articuno': '急冻鸟', 'zapdos': '闪电鸟', 'moltres': '火焰鸟',
    'dragonite': '快龙',
    'mewtwo': '超梦', 'mew': '梦幻',
    'chikorita': '菊草叶', 'bayleef': '月桂叶', 'meganium': '大竺葵',
    'cyndaquil': '火球鼠', 'quilava': '火岩鼠', 'typhlosion': '火暴兽',
    'totodile': '小锯鳄', 'croconaw': '蓝鳄', 'feraligatr': '大力鳄',
    'crobat': '叉字蝠', 'pichu': '皮丘', 'cleffa': '宝宝丁',
    'togepi': '波克比', 'togetic': '波克基古', 'togekiss': '波克基斯',
    'mareep': '咩咩羊', 'flaaffy': '茸茸羊', 'ampharos': '电龙',
    'espeon': '太阳伊布', 'umbreon': '月亮伊布',
    'scizor': '巨钳螳螂', 'heracross': '赫拉克罗斯',
    'skarmory': '盔甲鸟',
    'kingdra': '刺龙王',
    'tyranitar': '班基拉斯',
    'treecko': '木守宫', 'grovyle': '森林蜥蜴', 'sceptile': '蜥蜴王',
    'torchic': '火稚鸡', 'combusken': '力壮鸡', 'blaziken': '火焰鸡',
    'mudkip': '水跃鱼', 'marshtomp': '沼跃鱼', 'swampert': '巨沼怪',
    'gardevoir': '沙奈朵', 'sableye': '勾魂眼', 'mawile': '大嘴娃',
    'aggron': '波士可多拉', 'medicham': '恰雷姆',
    'flygon': '沙漠蜻蜓', 'altaria': '七夕青鸟',
    'zangoose': '猫鼬斩', 'seviper': '饭匙蛇',
    'milotic': '美纳斯', 'absol': '阿勃梭鲁',
    'salamence': '暴飞龙', 'metagross': '巨金怪',
    'latias': '拉帝亚斯', 'latios': '拉帝欧斯',
    'kyogre': '盖欧卡', 'groudon': '固拉多', 'rayquaza': '烈空坐',
    'turtwig': '草苗龟', 'grotle': '树林龟', 'torterra': '土台龟',
    'chimchar': '小火焰猴', 'monferno': '猛火猴', 'infernape': '烈焰猴',
    'piplup': '波加曼', 'prinplup': '波皇子', 'empoleon': '帝王拿波',
    'staraptor': '姆克鹰', 'luxray': '伦琴猫',
    'garchomp': '烈咬陆鲨', 'lucario': '路卡利欧',
    'weavile': '玛狃拉', 'magnezone': '自爆磁怪',
    'electivire': '电击魔兽', 'magmortar': '鸭嘴炎兽',
    'yanmega': '远古巨蜓', 'gliscor': '天蝎王',
    'mamoswine': '象牙猪', 'porygon-z': '多边兽Ｚ',
    'gallade': '艾路雷朵', 'probopass': '大朝北鼻',
    'dusknoir': '黑夜魔灵', 'froslass': '雪妖女',
    'azelf': '亚克诺姆', 'mesprit': '由克希', 'uxie': '艾姆利多',
    'dialga': '帝牙卢卡', 'palkia': '帕路奇亚', 'giratina': '骑拉帝纳',
    'heatran': '席多蓝恩', 'regigigas': '雷吉奇卡斯',
    'cresselia': '克雷色利亚', 'phione': '霏欧纳', 'manaphy': '玛纳霏',
    'darkrai': '达克莱伊', 'shaymin': '谢米', 'arceus': '阿尔宙斯',
    'victini': '比克提尼',
    'snivy': '藤藤蛇', 'servine': '青藤蛇', 'serperior': '君主蛇',
    'tepig': '暖暖猪', 'pignite': '炒炒猪', 'emboar': '炎武王',
    'oshawott': '水水獭', 'dewott': '双刃丸', 'samurott': '大剑鬼',
    'patrat': '探探鼠', 'watchog': '步哨鼠',
    'lillipup': '小约克', 'herdier': '哈约克', 'stoutland': '长毛狗',
    'purrloin': '扒手猫', 'liepard': '酷豹',
    'pansage': '花椰猴', 'simisage': '花椰猿',
    'pansear': '爆香猴', 'simisear': '爆香猿',
    'panpour': '冷水猴', 'simipour': '冷水猿',
    'munna': '食梦梦', 'musharna': '梦梦蚀',
    'pidove': '豆豆鸽', 'tranquill': '咕咕鸽', 'unfezant': '高傲雉鸡',
    'blitzle': '斑斑马', 'zebstrika': '雷电斑马',
    'roggenrola': '石丸子', 'boldore': '地幔岩', 'gigalith': '庞岩怪',
    'woobat': '滚滚蝙蝠', 'swoobat': '心蝙蝠',
    'drilbur': '螺钉地鼠', 'excadrill': '龙头地鼠',
    'audino': '差不多娃娃',
    'timburr': '搬运小匠', 'gurdurr': '铁骨土人', 'conkeldurr': '修缮老头',
    'tympole': '圆蝌蚪', 'palpitoad': '蓝蟾蜍', 'seismitoad': '蟾蜍王',
    'throh': '投摔鬼', 'sawk': '打击鬼',
    'sewaddle': '虫宝包', 'swadloon': '宝包茧', 'leavanny': '保姆虫',
    'venipede': '百足蜈蚣', 'whirlipede': '车轮球', 'scolipede': '蜈蚣王',
    'cottonee': '木棉球', 'whimsicott': '风妖精',
    'petilil': '百合根娃娃', 'lilligant': '裙儿小姐',
    'basculin': '野蛮鲈鱼',
    'sandile': '黑眼鳄', 'krokorok': '混混鳄', 'krookodile': '流氓鳄',
    'darumaka': '火红不倒翁', 'darmanitan': '达摩狒狒',
    'maractus': '沙铃仙人掌',
    'dwebble': '石居蟹', 'crustle': '岩殿居蟹',
    'scraggy': '滑滑小子', 'scrafty': '头巾混混',
    'sigilyph': '象征鸟',
    'yamask': '哭哭面具', 'cofagrigus': '死神棺',
    'tirtouga': '原盖海龟', 'carracosta': '肋骨海龟',
    'archen': '始祖小鸟', 'archeops': '始祖大鸟',
    'trubbish': '破破袋', 'garbodor': '灰尘山',
    'zorua': '索罗亚', 'zoroark': '索罗亚克',
    'minccino': '泡沫栗鼠', 'cinccino': '奇诺栗鼠',
    'gothita': '哥德宝宝', 'gothorita': '哥德小童', 'gothitelle': '哥德小姐',
    'solosis': '单卵细胞球', 'duosion': '双卵细胞球', 'reuniclus': '人造细胞卵',
    'ducklett': '鸭宝宝', 'swanna': '舞天鹅',
    'vanillite': '迷你冰', 'vanillish': '多多冰', 'vanilluxe': '双倍多多冰',
    'deerling': '四季鹿', 'sawsbuck': '萌芽鹿',
    'emolga': '电飞鼠',
    'karrablast': '盖盖虫', 'escavalier': '骑士蜗牛',
    'foongus': '哎呀球菇', 'amoonguss': '败露球菇',
    'frillish': '轻飘飘', 'jellicent': '胖嘟嘟',
    'alomomola': '保姆曼波',
    'joltik': '电电虫', 'galvantula': '电蜘蛛',
    'ferroseed': '种子铁球', 'ferrothorn': '铁荆棘',
    'klink': '齿轮儿', 'klang': '齿轮组', 'klinklang': '齿轮怪',
    'tynamo': '麻麻小鱼', 'eelektrik': '麻麻鳗', 'eelektross': '麻麻鳗鱼王',
    'elgyem': '小灰怪', 'beheeyem': '大宇怪',
    'litwick': '烛光灵', 'lampent': '灯火幽灵', 'chandelure': '水晶灯火灵',
    'axew': '牙牙', 'fraxure': '斧牙龙', 'haxorus': '双斧战龙',
    'cubchoo': '喷嚏熊', 'beartic': '冻原熊',
    'cryogonal': '几何雪花',
    'shelmet': '小嘴蜗', 'accelgor': '敏捷虫',
    'stunfisk': '泥巴鱼',
    'mienfoo': '功夫鼬', 'mienshao': '师父鼬',
    'druddigon': '赤面龙',
    'golett': '泥偶小人', 'golurk': '泥偶巨人',
    'pawniard': '驹刀小兵', 'bisharp': '劈斩司令',
    'bouffalant': '爆炸头水牛',
    'rufflet': '毛头小鹰', 'braviary': '勇士雄鹰',
    'vullaby': '秃鹰丫头', 'mandibuzz': '秃鹰娜',
    'heatmor': '熔蚁兽', 'durant': '铁蚁',
    'deino': '单首龙', 'zweilous': '双首暴龙', 'hydreigon': '三首恶龙',
    'larvesta': '燃烧虫', 'volcarona': '火神蛾',
    'cobalion': '勾帕路翁', 'terrakion': '代拉基翁', 'virizion': '毕力吉翁',
    'tornadus': '龙卷云', 'thundurus': '雷电云', 'landorus': '土地云',
    'reshiram': '莱希拉姆', 'zekrom': '捷克罗姆', 'kyurem': '酋雷姆',
    'keldeo': '凯路迪欧', 'meloetta': '美洛耶塔', 'genesect': '盖诺赛克特',
    'chespin': '哈力栗', 'quilladin': '胖胖哈力', 'chesnaught': '布里卡隆',
    'fennekin': '火狐狸', 'braixen': '长尾火狐', 'delphox': '妖火红狐',
    'froakie': '呱呱泡蛙', 'frogadier': '呱头蛙', 'greninja': '甲贺忍蛙',
    'bunnelby': '掘掘兔', 'diggersby': '掘地兔',
    'fletchling': '小箭雀', 'fletchinder': '火箭雀', 'talonflame': '烈箭鹰',
    'scatterbug': '粉蝶虫', 'spewpa': '粉蝶蛹', 'vivillon': '彩粉蝶',
    'litleo': '小狮狮', 'pyroar': '火炎狮',
    'flabebe': '花蓓蓓', 'floette': '花叶蒂', 'florges': '花洁夫人',
    'skiddo': '坐骑小羊', 'gogoat': '坐骑山羊',
    'pancham': '顽皮熊猫', 'pangoro': '流氓熊猫',
    'furfrou': '多丽米亚',
    'espurr': '妙喵', 'meowstic': '超能妙喵',
    'honedge': '独剑鞘', 'doublade': '双剑鞘', 'aegislash': '坚盾剑怪',
    'spritzee': '粉香香', 'aromatisse': '芳香精',
    'swirlix': '绵绵泡芙', 'slurpuff': '胖甜妮',
    'inkay': '好啦鱿', 'malamar': '乌贼王',
    'binacle': '龟脚脚', 'barbaracle': '龟足巨铠',
    'skrelp': '垃垃藻', 'dragalge': '毒藻龙',
    'clauncher': '铁臂枪虾', 'clawitzer': '钢炮臂虾',
    'helioptile': '伞电蜥', 'heliolisk': '光电伞蜥',
    'tyrunt': '宝宝暴龙', 'tyrantrum': '怪颚龙',
    'amaura': '冰雪龙', 'aurorus': '冰雪巨龙',
    'sylveon': '仙子伊布',
    'hawlucha': '摔角鹰人',
    'dedenne': '咚咚鼠',
    'carbink': '小碎钻',
    'goomy': '黏黏宝', 'sliggoo': '黏美儿', 'goodra': '黏美龙',
    'klefki': '钥圈儿',
    'phantump': '小木灵', 'trevenant': '朽木妖',
    'pumpkaboo': '南瓜精', 'gourgeist': '南瓜怪人',
    'bergmite': '冰宝', 'avalugg': '冰岩怪',
    'noibat': '嗡蝠', 'noivern': '音波飞龙',
    'xerneas': '哲尔尼亚斯', 'yveltal': '伊裴尔塔尔', 'zygarde': '基格尔德',
    'diancie': '蒂安希', 'hoopa': '胡帕', 'volcanion': '波尔凯尼恩',
    'rowlet': '木木枭', 'dartrix': '投羽枭', 'decidueye': '狙射树枭',
    'litten': '火斑喵', 'torracat': '炎热喵', 'incineroar': '炽焰咆哮虎',
    'popplio': '球球海狮', 'brionne': '花漾海狮', 'primarina': '西狮海壬',
    'pikipek': '小笃儿', 'trumbeak': '喇叭啄鸟', 'toucannon': '铳嘴大鸟',
    'yungoos': '猫鼬探长', 'gumshoos': '猫鼬少',
    'grubbin': '强颚鸡母虫', 'charjabug': '虫电宝', 'vikavolt': '锹农炮虫',
    'crabrawler': '好胜蟹', 'crabominable': '好胜毛蟹',
    'oricorio': '花舞鸟',
    'cutiefly': '萌虻', 'ribombee': '蝶结萌虻',
    'rockruff': '岩狗狗', 'lycanroc': '鬃岩狼人',
    'wishiwashi': '弱丁鱼',
    'mareanie': '好坏星', 'toxapex': '超坏星',
    'mudbray': '泥驴仔', 'mudsdale': '重泥挽马',
    'dewpider': '滴蛛', 'araquanid': '滴蛛霸',
    'fomantis': '伪螳草', 'lurantis': '兰螳花',
    'morelull': '睡睡菇', 'shiinotic': '灯罩夜菇',
    'salandit': '夜盗火蜥', 'salazzle': '焰后蜥',
    'stufful': '童偶熊', 'bewear': '穿着熊',
    'bounsweet': '甜竹竹', 'steenee': '甜舞妮', 'tsareena': '甜冷美后',
    'comfey': '花疗环环',
    'oranguru': '智挥猩', 'passimian': '投掷猴',
    'wimpod': '胆小虫', 'golisopod': '具甲武者',
    'sandygast': '沙丘娃', 'palossand': '噬沙堡爷',
    'pyukumuku': '拳海参',
    'type-null': '属性：空', 'silvally': '银伴战兽',
    'minior': '小陨星',
    'komala': '树枕尾熊',
    'turtonator': '爆焰龟兽',
    'togedemaru': '托戈德玛尔',
    'mimikyu': '谜拟Ｑ',
    'bruxish': '磨牙彩皮鱼',
    'drampa': '老翁龙',
    'dhelmise': '破破舵轮',
    'jangmo-o': '心鳞宝', 'hakamo-o': '鳞甲龙', 'kommo-o': '杖尾鳞甲龙',
    'tapu-koko': '卡璞・鸣鸣', 'tapu-lele': '卡璞・蝶蝶',
    'tapu-bulu': '卡璞・哞哞', 'tapu-fini': '卡璞・鳍鳍',
    'cosmog': '科斯莫古', 'cosmoem': '科斯莫姆',
    'solgaleo': '索尔迦雷欧', 'lunala': '露奈雅拉',
    'nihilego': '虚吾伊德', 'buzzwole': '爆肌蚊', 'pheromosa': '费洛美螂',
    'xurkitree': '电束木', 'celesteela': '铁火辉夜', 'kartana': '纸御剑',
    'guzzlord': '恶食大王', 'necrozma': '奈克洛兹玛',
    'magearna': '玛机雅娜', 'marshadow': '玛夏多',
    'zeraora': '捷拉奥拉', 'meltan': '美录坦', 'melmetal': '美录梅塔',
    'grookey': '敲音猴', 'thwackey': '啪咚猴', 'rillaboom': '轰擂金刚猩',
    'scorbunny': '炎兔儿', 'raboot': '腾蹴小将', 'cinderace': '闪焰王牌',
    'sobble': '泪眼蜥', 'drizzile': '变涩蜥', 'inteleon': '千面避役',
    'skwovet': '贪心栗鼠', 'greedent': '藏饱栗鼠',
    'rookidee': '稚山雀', 'corvisquire': '蓝鸦', 'corviknight': '钢铠鸦',
    'blipbug': '索侦虫', 'dotler': '虫电宝', 'orbeetle': '以欧路普',
    'nickit': '偷儿狐', 'thievul': '狐大盗',
    'gossifleur': '幼棉棉', 'eldegoss': '白蓬蓬',
    'wooloo': '毛辫羊', 'dubwool': '毛毛角羊',
    'chewtle': '咬咬龟', 'drednaw': '暴噬龟',
    'yamper': '来电汪', 'boltund': '逐电犬',
    'rolycoly': '小炭仔', 'carkol': '大炭车', 'coalossal': '巨炭山',
    'applin': '啃果虫', 'flapple': '苹裹龙', 'appletun': '丰蜜龙',
    'silicobra': '沙包蛇', 'sandaconda': '沙螺蟒',
    'cramorant': '古月鸟',
    'arrokuda': '刺梭鱼', 'barraskewda': '戽斗尖梭',
    'toxel': '毒电婴', 'toxtricity': '颤弦蝾螈',
    'sizzlipede': '烧火蚣', 'centiskorch': '焚焰蚣',
    'clobbopus': '拳拳蛸', 'grapploct': '八爪武师',
    'sinistea': '来悲茶', 'polteageist': '怖思壶',
    'hatenna': '迷布莉姆', 'hattrem': '提布莉姆', 'hatterene': '布莉姆温',
    'impidimp': '捣蛋小妖', 'morgrem': '诈唬魔', 'grimmsnarl': '长毛巨魔',
    'obstagoon': '堵拦熊',
    'perrserker': '喵头目',
    'cursola': '魔灵珊瑚',
    'sirfetchd': '葱游兵',
    'mr-rime': '踏冰人偶',
    'runerigus': '死神板',
    'milcery': '小仙奶', 'alcremie': '霜奶仙',
    'falinks': '列阵兵',
    'pincurchin': '啪嚓海胆',
    'snom': '雪吞虫', 'frosmoth': '雪绒蛾',
    'stonjourner': '巨石丁',
    'eiscue': '冰砌鹅',
    'indeedee': '爱管侍',
    'morpeko': '莫鲁贝可',
    'cufant': '铜象', 'copperajah': '大王铜象',
    'dracozolt': '雷鸟龙', 'arctozolt': '雷鸟海兽',
    'dracovish': '鳃鱼龙', 'arctovish': '鳃鱼海兽',
    'duraludon': '铝钢龙',
    'dreepy': '多龙梅西亚', 'drakloak': '多龙奇', 'dragapult': '多龙巴鲁托',
    'zacian': '苍响', 'zamazenta': '藏玛然特', 'eternatus': '无极汰那',
    'kubfu': '熊徒弟', 'urshifu': '武道熊师',
    'zarude': '萨戮德', 'regieleki': '雷吉艾勒奇', 'regidrago': '雷吉铎拉戈',
    'glastrier': '雪暴马', 'spectrier': '灵幽马', 'calyrex': '蕾冠王',
    'sprigatito': '新叶喵', 'floragato': '蒂蕾喵', 'meowscarada': '魔幻假面喵',
    'fuecoco': '呆火鳄', 'crocalor': '炙烫鳄', 'skeledirge': '骨纹巨声鳄',
    'quaxly': '润水鸭', 'quaxwell': '涌跃鸭', 'quaquaval': '狂欢浪舞鸭',
    'lechonk': '爱吃豚', 'oinkologne': '飘香豚',
    'tarountula': '团珠蛛', 'spidops': '操陷蛛',
    'nymble': '豆蟋蟀', 'lokix': '烈腿蝗',
    'pawmi': '布拨', 'pawmo': '布土拨', 'pawmot': '巴布土拨',
    'tandemaus': '一对鼠', 'maushold': '一家鼠',
    'fidough': '狗仔包', 'dachsbun': '麻花犬',
    'smoliv': '迷你芙', 'dolliv': '奥利纽', 'arboliva': '奥利瓦',
    'squawkabilly': '怒鹦哥',
    'nacli': '盐石宝', 'naclstack': '盐石垒', 'garganacl': '盐石巨灵',
    'charcadet': '炭小侍', 'armarouge': '红莲铠骑', 'ceruledge': '苍炎刃鬼',
    'tadbulb': '光蚪仔', 'bellibolt': '电肚蛙',
    'wattrel': '电海燕', 'kilowattrel': '大电海燕',
    'maschiff': '偶叫獒', 'mabosstiff': '獒教父',
    'shroodle': '滋汁鼹', 'grafaiai': '涂标客',
    'bramblin': '纳噬草', 'brambleghast': '怖纳噬草',
    'toedscool': '原野水母', 'toedscruel': '陆地水母',
    'klawf': '毛崖蟹',
    'capsakid': '热辣娃', 'scovillain': '狠辣椒',
    'rellor': '虫滚泥', 'rabasca': '虫甲圣',
    'flittle': '飘飘雏', 'espathra': '超能艳鸵',
    'tinkatink': '小锻匠', 'tinkatuff': '巧锻匠', 'tinkaton': '巨锻匠',
    'wiglett': '海地鼠', 'wugtrio': '三海地鼠',
    'bombirdier': '下石鸟',
    'finizen': '波普海豚', 'palafin': '海豚侠',
    'varoom': '噗隆隆', 'revavroom': '普隆隆姆',
    'cyclizar': '摩托蜥',
    'orthworm': '拖拖蚓',
    'glimmet': '晶光芽', 'glimmora': '晶光花',
    'greavard': '墓仔狗', 'houndstone': '墓扬犬',
    'flamigo': '缠红鹤',
    'cetoddle': '走鲸', 'cetitan': '浩大鲸',
    'veluza': '轻身鳕',
    'dondozo': '吃吼霸',
    'tatsugiri': '米立龙',
    'annihilape': '弃世猴',
    'clodsire': '土王',
    'farigiraf': '奇麒麟',
    'dudunsparce': '土龙节节',
    'kingambit': '仆刀将军',
    'great-tusk': '雄伟牙', 'scream-tail': '吼叫尾', 'brute-bonnet': '猛恶菇',
    'flutter-mane': '振翼发', 'slither-wing': '爬地翅', 'sandy-shocks': '沙铁皮',
    'iron-treads': '铁辙迹', 'iron-bundle': '铁包袱', 'iron-hands': '铁臂膀',
    'iron-jugulis': '铁脖颈', 'iron-moth': '铁毒蛾', 'iron-thorns': '铁荆棘',
    'frigibax': '凉脊龙', 'arctibax': '冻脊龙', 'baxcalibur': '戟脊龙',
    'gimmighoul': '索财灵', 'gholdengo': '赛富豪',
    'wo-chien': '古简蜗', 'chien-pao': '古剑豹', 'ting-lu': '古鼎鹿', 'chi-yu': '古玉鱼',
    'roaring-moon': '轰鸣月', 'iron-valiant': '铁武者',
    'koraidon': '故勒顿', 'miraidon': '密勒顿',
    'walking-wake': '波荡水', 'iron-leaves': '铁斑叶',
    'dipplin': '裹蜜虫', 'poltchageist': '斯魔茶', 'sinistcha': '来悲粗茶',
    'okidogi': '吉雉鸡', 'munkidori': '愿增猿', 'fezandipiti': '够赞狗',
    'ogerpon': '厄诡椪',
    'archaludon': '铝钢桥龙',
    'hydrapple': '蜜集大蛇',
    'gouging-fire': '破空焰', 'raging-bolt': '猛雷鼓',
    'iron-boulder': '铁磐岩', 'iron-crown': '铁头壳',
    'terapagos': '太乐巴戈斯', 'pecharunt': '桃歹郎',
}

def load_extended_maps():
    ext = {'pokemon': {}, 'move': {}}
    fp = os.path.join(DATA_DIR, 'pokemon_name_map.csv')
    if os.path.exists(fp):
        try:
            df = pd.read_csv(fp)
            ext['pokemon'] = dict(zip(df['en_name'].astype(str).str.strip().str.lower(),
                                      df['cn_name'].astype(str).str.strip()))
        except Exception:
            pass
    return ext

EXT_MAPS = load_extended_maps()

def get_pokemon_cn(name):
    key = str(name).strip().lower()
    return EXT_MAPS['pokemon'].get(key) or POKEMON_CN_MAP.get(key, name)

def get_type_cn(t):
    if pd.isna(t) or str(t).lower() in ('none', '', 'nan'):
        return ''
    return TYPE_CN.get(str(t).strip().lower(), str(t))

MOVE_TAGS = {
    'fake-out':       {'category': '先制控场', 'priority': 5,
                       'desc': '击掌奇袭：双打最强先制，首回合必畏缩，破气势披带'},
    'quick-attack':   {'category': '先制', 'priority': 2, 'desc': '电光一闪：优先出手，补刀用'},
    'aqua-jet':       {'category': '先制', 'priority': 2, 'desc': '水流喷射：水系先制'},
    'mach-punch':     {'category': '先制', 'priority': 2, 'desc': '音速拳：格斗先制'},
    'bullet-punch':   {'category': '先制', 'priority': 2, 'desc': '子弹拳：钢系先制'},
    'ice-shard':      {'category': '先制', 'priority': 2, 'desc': '冰砾：冰系先制'},
    'shadow-sneak':   {'category': '先制', 'priority': 2, 'desc': '影子偷袭：幽灵先制'},
    'sucker-punch':   {'category': '先制', 'priority': 2, 'desc': '突袭：恶系先制，对方用攻击技能时优先'},
    'extreme-speed':  {'category': '先制', 'priority': 3, 'desc': '神速：+2先制，高威力'},
    'vacuum-wave':    {'category': '先制', 'priority': 2, 'desc': '真空波：格斗特攻先制'},
    'water-shuriken': {'category': '先制', 'priority': 2, 'desc': '飞水手里剑：水系先制，可能连击'},
    'accelerock':     {'category': '先制', 'priority': 2, 'desc': '冲岩：岩石先制'},
    'parting-shot':   {'category': '辅助轮转', 'priority': 5,
                       'desc': '抛下狠话：降对手双攻并换人，咆哮虎核心'},
    'u-turn':         {'category': '辅助轮转', 'priority': 4, 'desc': '急速折返：攻击后安全换人'},
    'volt-switch':    {'category': '辅助轮转', 'priority': 4, 'desc': '伏特替换：电系版急速折返'},
    'flip-turn':      {'category': '辅助轮转', 'priority': 4, 'desc': '快速折返：水系版急速折返'},
    'baton-pass':     {'category': '辅助轮转', 'priority': 2, 'desc': '接力棒：传递能力变化'},
    'teleport':       {'category': '辅助轮转', 'priority': 2, 'desc': '瞬间移动：安全换人'},
    'follow-me':      {'category': '双打核心', 'priority': 5,
                       'desc': '看我嘛：吸引单体攻击保护队友'},
    'rage-powder':    {'category': '双打核心', 'priority': 4, 'desc': '愤怒粉：虫系版看我嘛'},
    'wide-guard':     {'category': '双打核心', 'priority': 4, 'desc': '广域防守：抵挡全体攻击（地震、冲浪等）'},
    'quick-guard':    {'category': '双打核心', 'priority': 3, 'desc': '快速防守：抵挡先制技能'},
    'helping-hand':   {'category': '双打核心', 'priority': 3, 'desc': '帮助：队友技能威力+50%'},
    'tailwind':       {'category': '双打核心', 'priority': 4, 'desc': '顺风：全队速度翻倍4回合'},
    'trick-room':     {'category': '双打核心', 'priority': 3, 'desc': '戏法空间：慢速先出手'},
    'ally-switch':    {'category': '双打核心', 'priority': 2, 'desc': '交换场地：与队友互换位置'},
    'decorate':       {'category': '双打核心', 'priority': 3, 'desc': '装饰：队友物攻特攻+2'},
    'coaching':       {'category': '双打核心', 'priority': 3, 'desc': '指导：队友物攻物防+1'},
    'howl':           {'category': '双打核心', 'priority': 2, 'desc': '长嚎：全队物攻+1'},
    'life-dew':       {'category': '双打核心', 'priority': 3, 'desc': '生命水滴：回复全场队友25%HP'},
    'will-o-wisp':    {'category': '异常干扰', 'priority': 4, 'desc': '鬼火：物攻手克星，烧伤降物攻'},
    'taunt':          {'category': '异常干扰', 'priority': 3, 'desc': '挑衅：封锁对方变化技能4回合'},
    'thunder-wave':   {'category': '异常干扰', 'priority': 3, 'desc': '电磁波：降速+麻痹，控速核心'},
    'toxic':          {'category': '异常干扰', 'priority': 2, 'desc': '剧毒：每回合伤害递增'},
    'toxic-spikes':   {'category': '异常干扰', 'priority': 2, 'desc': '毒菱：换入中毒'},
    'stealth-rock':   {'category': '异常干扰', 'priority': 2, 'desc': '隐形岩：换入岩钉伤害'},
    'spikes':         {'category': '异常干扰', 'priority': 2, 'desc': '撒菱：换入伤害'},
    'encore':         {'category': '异常干扰', 'priority': 3, 'desc': '再来一次：强迫对方重复同一招'},
    'disable':        {'category': '异常干扰', 'priority': 2, 'desc': '定身法：封印对方最后使用的技能'},
    'torment':        {'category': '异常干扰', 'priority': 1, 'desc': '无理取闹：对方不能连续使用同一招'},
    'swagger':        {'category': '异常干扰', 'priority': 1, 'desc': '虚张声势：对方混乱且物攻+2'},
    'confuse-ray':    {'category': '异常干扰', 'priority': 1, 'desc': '奇异之光：对方混乱'},
    'yawn':           {'category': '异常干扰', 'priority': 2, 'desc': '哈欠：下回合对方睡眠'},
    'hypnosis':       {'category': '异常干扰', 'priority': 2, 'desc': '催眠术：对方睡眠'},
    'sleep-powder':   {'category': '异常干扰', 'priority': 2, 'desc': '催眠粉：对方睡眠'},
    'spore':          {'category': '异常干扰', 'priority': 3, 'desc': '蘑菇孢子：100%催眠，斗笠菇核心'},
    'stun-spore':     {'category': '异常干扰', 'priority': 1, 'desc': '麻痹粉：对方麻痹'},
    'glare':          {'category': '异常干扰', 'priority': 2, 'desc': '大蛇瞪眼：对方麻痹'},
    'nuzzle':         {'category': '异常干扰', 'priority': 2, 'desc': '蹭蹭脸颊：100%麻痹'},
    'knock-off':      {'category': '干扰', 'priority': 3, 'desc': '拍落：打落道具，威力1.5倍'},
    'throat-chop':    {'category': '干扰', 'priority': 2, 'desc': '地狱突刺：封印声音技能2回合'},
    'toxic-thread':   {'category': '异常干扰', 'priority': 2, 'desc': '毒丝：剧毒+减速'},
    'swords-dance':   {'category': '强化', 'priority': 3, 'desc': '剑舞：物攻+2'},
    'dragon-dance':   {'category': '强化', 'priority': 4, 'desc': '龙之舞：物攻速度+1'},
    'nasty-plot':     {'category': '强化', 'priority': 3, 'desc': '诡计：特攻+2'},
    'calm-mind':      {'category': '强化', 'priority': 2, 'desc': '冥想：特攻特防+1'},
    'bulk-up':        {'category': '强化', 'priority': 2, 'desc': '健美：物攻物防+1'},
    'shell-smash':    {'category': '强化', 'priority': 3, 'desc': '破壳：速攻大幅上升，双防下降'},
    'quiver-dance':   {'category': '强化', 'priority': 4, 'desc': '蝶舞：特攻特防速度+1'},
    'geomancy':       {'category': '强化', 'priority': 3, 'desc': '大地掌控：特攻特防速度+2（蓄力）'},
    'coil':           {'category': '强化', 'priority': 2, 'desc': '盘蜷：物攻物防命中+1'},
    'iron-defense':   {'category': '强化', 'priority': 1, 'desc': '铁壁：物防+2'},
    'amnesia':        {'category': '强化', 'priority': 1, 'desc': '瞬间失忆：特防+2'},
    'cosmic-power':   {'category': '强化', 'priority': 1, 'desc': '宇宙力量：双防+1'},
    'stockpile':      {'category': '强化', 'priority': 1, 'desc': '蓄力：蓄力次数+1'},
    'belly-drum':     {'category': '强化', 'priority': 2, 'desc': '腹鼓：物攻+6，损失50%HP'},
    'shift-gear':     {'category': '强化', 'priority': 3, 'desc': '换挡：物攻+1速度+2'},
    'rock-polish':    {'category': '强化', 'priority': 2, 'desc': '岩石打磨：速度+2'},
    'agility':        {'category': '强化', 'priority': 2, 'desc': '高速移动：速度+2'},
    'autotomize':     {'category': '强化', 'priority': 2, 'desc': '身体轻量化：速度+2'},
    'work-up':        {'category': '强化', 'priority': 1, 'desc': '自我激励：物攻特攻+1'},
    'hone-claws':     {'category': '强化', 'priority': 1, 'desc': '磨爪：物攻命中+1'},
    'roost':          {'category': '回复', 'priority': 3,
                       'desc': '羽栖：回复50%HP，飞行系暂时失去飞行属性'},
    'recover':        {'category': '回复', 'priority': 3, 'desc': '自我再生：回复50%HP'},
    'slack-off':      {'category': '回复', 'priority': 3, 'desc': '偷懒：回复50%HP'},
    'morning-sun':    {'category': '回复', 'priority': 2, 'desc': '晨光：回复HP（受天气影响）'},
    'moonlight':      {'category': '回复', 'priority': 2, 'desc': '月光：回复HP（受天气影响）'},
    'synthesis':      {'category': '回复', 'priority': 2, 'desc': '光合作用：回复HP（受天气影响）'},
    'soft-boiled':    {'category': '回复', 'priority': 3, 'desc': '生蛋：回复50%HP'},
    'milk-drink':     {'category': '回复', 'priority': 3, 'desc': '喝牛奶：回复50%HP'},
    'drain-punch':    {'category': '回复', 'priority': 3, 'desc': '吸取拳：攻击回复50%伤害HP'},
    'giga-drain':     {'category': '回复', 'priority': 3, 'desc': '终极吸取：攻击回复50%伤害HP'},
    'draining-kiss':  {'category': '回复', 'priority': 2, 'desc': '吸取之吻：攻击回复75%伤害HP'},
    'leech-life':     {'category': '回复', 'priority': 2, 'desc': '吸血：攻击回复75%伤害HP'},
    'parabolic-charge':{'category': '回复', 'priority': 2, 'desc': '抛物面充电：攻击回复50%伤害HP'},
    'strength-sap':   {'category': '回复', 'priority': 3, 'desc': '吸取力量：回复量=对方物攻数值，并降对方物攻'},
    'shore-up':       {'category': '回复', 'priority': 3, 'desc': '集沙：回复50%HP（沙暴下回复66%）'},
    'aqua-ring':      {'category': '回复', 'priority': 1, 'desc': '水流环：每回合回复1/16HP'},
    'ingrain':        {'category': '回复', 'priority': 1, 'desc': '扎根：每回合回复1/16HP，不可换人'},
    'leech-seed':     {'category': '回复', 'priority': 2, 'desc': '寄生种子：每回合吸取对方1/8HP'},
    'rest':           {'category': '回复', 'priority': 1, 'desc': '睡觉：回复全部HP，但睡眠2回合'},
    'flare-blitz':    {'category': '本系输出', 'priority': 3, 'desc': '闪焰冲锋：火系高威力本系，反伤1/3'},
    'darkest-lariat': {'category': '本系输出', 'priority': 3, 'desc': 'DD金钩臂：恶系本系，无视对方能力变化'},
    'superpower':     {'category': '高威力', 'priority': 2, 'desc': '蛮力：格斗高威力，降自身双防'},
    'close-combat':   {'category': '本系输出', 'priority': 3, 'desc': '近身战：格斗高威力本系，降自身双防'},
    'earthquake':     {'category': '高威力', 'priority': 2, 'desc': '地震：地面高威力，双打打全体'},
    'protect':        {'category': '双打核心', 'priority': 3, 'desc': '守住：本回合免疫攻击，双打神技'},
    'substitute':     {'category': '辅助', 'priority': 2, 'desc': '替身：用25%HP制造替身'},
}

TYPE_CHART = {
    'normal':   {'fighting': 2, 'ghost': 0},
    'fire':     {'water': 2, 'ground': 2, 'rock': 2,
                 'fire': 0.5, 'grass': 0.5, 'ice': 0.5, 'bug': 0.5, 'steel': 0.5, 'fairy': 0.5},
    'water':    {'electric': 2, 'grass': 2,
                 'fire': 0.5, 'water': 0.5, 'ice': 0.5, 'steel': 0.5},
    'electric': {'ground': 2,
                 'electric': 0.5, 'flying': 0.5, 'steel': 0.5},
    'grass':    {'fire': 2, 'ice': 2, 'poison': 2, 'flying': 2, 'bug': 2,
                 'water': 0.5, 'electric': 0.5, 'grass': 0.5, 'ground': 0.5},
    'ice':      {'fire': 2, 'fighting': 2, 'rock': 2, 'steel': 2,
                 'ice': 0.5},
    'fighting': {'flying': 2, 'psychic': 2, 'fairy': 2,
                 'bug': 0.5, 'rock': 0.5, 'dark': 0.5},
    'poison':   {'ground': 2, 'psychic': 2,
                 'grass': 0.5, 'fighting': 0.5, 'poison': 0.5, 'bug': 0.5, 'fairy': 0.5},
    'ground':   {'water': 2, 'grass': 2, 'ice': 2,
                 'electric': 0, 'poison': 0.5, 'rock': 0.5},
    'flying':   {'electric': 2, 'ice': 2, 'rock': 2,
                 'grass': 0.5, 'fighting': 0.5, 'bug': 0.5, 'ground': 0},
    'psychic':  {'bug': 2, 'ghost': 2, 'dark': 2,
                 'fighting': 0.5, 'psychic': 0.5},
    'bug':      {'fire': 2, 'flying': 2, 'rock': 2,
                 'grass': 0.5, 'fighting': 0.5, 'ground': 0.5},
    'rock':     {'water': 2, 'grass': 2, 'fighting': 2, 'ground': 2, 'steel': 2,
                 'fire': 0.5, 'normal': 0.5, 'flying': 0.5, 'poison': 0.5, 'bug': 0.5},
    'ghost':    {'ghost': 2, 'dark': 2,
                 'normal': 0, 'fighting': 0, 'poison': 0.5, 'bug': 0.5},
    'dragon':   {'ice': 2, 'dragon': 2, 'fairy': 2,
                 'fire': 0.5, 'water': 0.5, 'electric': 0.5, 'grass': 0.5},
    'dark':     {'fighting': 2, 'bug': 2, 'fairy': 2,
                 'ghost': 0.5, 'dark': 0.5, 'psychic': 0},
    'steel':    {'fire': 2, 'fighting': 2, 'ground': 2,
                 'normal': 0.5, 'grass': 0.5, 'ice': 0.5, 'flying': 0.5,
                 'psychic': 0.5, 'bug': 0.5, 'rock': 0.5, 'dragon': 0.5,
                 'steel': 0.5, 'fairy': 0.5, 'poison': 0},
    'fairy':    {'poison': 2, 'steel': 2,
                 'fighting': 0.5, 'bug': 0.5, 'dark': 0.5, 'dragon': 0},
}

COVERAGE_MAP = {
    'fighting': ['flying', 'psychic', 'fairy', 'poison', 'bug'],
    'ground':   ['flying', 'bug', 'grass'],
    'rock':     ['fighting', 'ground', 'steel', 'water', 'grass'],
    'water':    ['water', 'grass', 'dragon'],
    'grass':    ['fire', 'poison', 'flying', 'bug', 'steel', 'grass', 'dragon'],
    'fire':     ['fire', 'water', 'rock', 'dragon'],
    'electric': ['ground', 'grass', 'electric', 'dragon'],
    'ice':      ['fire', 'water', 'ice', 'steel'],
    'dragon':   ['steel'],
    'dark':     ['fighting', 'bug', 'fairy'],
    'fairy':    ['fire', 'poison', 'steel'],
    'psychic':  ['psychic', 'dark', 'steel'],
    'poison':   ['ground', 'rock', 'ghost', 'steel', 'poison'],
    'bug':      ['fire', 'fighting', 'poison', 'flying', 'ghost', 'steel', 'fairy'],
    'flying':   ['electric', 'rock', 'steel', 'ice'],
    'steel':    ['fire', 'fighting', 'ground'],
    'ghost':    ['dark'],
    'normal':   ['rock', 'steel', 'ghost'],
}

_dfs = {}

def load_data():
    global _dfs
    mwc = os.path.join(DATA_DIR, 'moves_with_chinese.csv')
    if os.path.exists(mwc):
        _dfs['moves'] = pd.read_csv(mwc)
    else:
        _dfs['moves'] = pd.read_csv(os.path.join(DATA_DIR, 'moves.csv'))
    _dfs['pokemon'] = pd.read_csv(os.path.join(DATA_DIR, 'pokemon.csv'))
    _dfs['pokemon_moves'] = pd.read_csv(os.path.join(DATA_DIR, 'pokemon_moves.csv'))
    for k in _dfs:
        _dfs[k].columns = [c.lower() for c in _dfs[k].columns]
    if 'secondary_type' in _dfs['pokemon'].columns:
        _dfs['pokemon']['secondary_type'] = _dfs['pokemon']['secondary_type'].replace(
            ['None', 'none', 'NONE'], pd.NA)

def get_move_info(move_name):
    df = _dfs['moves']
    res = df[df['name'].str.lower() == str(move_name).lower()]
    if res.empty and 'name_cn' in df.columns:
        res = df[df['name_cn'] == move_name]
    if not res.empty:
        return res.iloc[0]
    return None

def get_pokemon_info(name):
    df = _dfs['pokemon']
    res = df[df['name'].str.lower() == str(name).lower()]
    if not res.empty:
        return res.iloc[0]
    all_maps = {**POKEMON_CN_MAP, **EXT_MAPS['pokemon']}
    for en, cn in all_maps.items():
        if cn == name:
            res = df[df['name'].str.lower() == en]
            if not res.empty:
                return res.iloc[0]
    for en, cn in all_maps.items():
        if name in cn:
            res = df[df['name'].str.lower() == en]
            if not res.empty:
                return res.iloc[0]
    res = df[df['name'].str.lower().str.contains(str(name).lower())]
    if not res.empty:
        return res.iloc[0]
    return None

def analyze_type_defense(type1, type2=None):
    t1 = str(type1).lower()
    t2 = str(type2).lower() if type2 and str(type2).lower() not in ('none', '', 'nan') else None
    weaknesses = {}
    resistances = {}
    immunities = {}
    all_types = [k for k in TYPE_CN.keys() if k != 'none']
    for atk_type in all_types:
        mult = 1.0
        if t1 in TYPE_CHART and atk_type in TYPE_CHART[t1]:
            mult *= TYPE_CHART[t1][atk_type]
        if t2 and t2 in TYPE_CHART and atk_type in TYPE_CHART[t2]:
            mult *= TYPE_CHART[t2][atk_type]
        if mult == 0:
            immunities[atk_type] = 0
        elif mult > 1:
            weaknesses[atk_type] = mult
        elif mult < 1:
            resistances[atk_type] = mult
    return weaknesses, resistances, immunities

def recommend_moves(pokemon_row, battle_format='doubles'):
    poke_name = pokemon_row['name']
    type1 = str(pokemon_row['primary_type']).lower()
    type2 = str(pokemon_row.get('secondary_type', '')).lower()
    if type2 in ('none', '', 'nan'):
        type2 = None
    stab_types = [t for t in [type1, type2] if t]
    pm_df = _dfs['pokemon_moves']
    pool = pm_df[pm_df['pokemon_name'].str.lower() == poke_name.lower()]['move_name'].unique()
    candidates = []
    seen_names = set()
    for move_name in pool:
        info = get_move_info(move_name)
        if info is None:
            continue
        mn = str(move_name).lower()
        if mn in seen_names:
            continue
        seen_names.add(mn)
        tag = MOVE_TAGS.get(mn, {})
        move_type = str(info.get('type', '')).lower()
        is_stab = move_type in stab_types
        power = info.get('power', 0)
        if pd.isna(power):
            power = 0
        else:
            power = int(power)
        category = tag.get('category', '')
        priority = tag.get('priority', 0)
        desc = tag.get('desc', '')
        if not category:
            if is_stab and power >= 75:
                category = '本系输出'
                priority = 2
                desc = f'{get_type_cn(move_type)}系本系高威力技能'
            elif power >= 100:
                category = '高威力'
                priority = 1
                desc = f'{power}威力覆盖打击'
            else:
                continue
        name_cn = ''
        if 'name_cn' in info and pd.notna(info['name_cn']):
            name_cn = str(info['name_cn'])
        if not name_cn:
            name_cn = move_name
        candidates.append({
            'name': move_name,
            'name_cn': name_cn,
            'power': power if power else '-',
            'accuracy': int(info['accuracy']) if pd.notna(info.get('accuracy')) else '-',
            'pp': int(info['pp']) if pd.notna(info.get('pp')) else '-',
            'type': get_type_cn(move_type),
            'category': category,
            'reason': desc,
            'priority': priority,
        })
    candidates.sort(key=lambda x: x['priority'], reverse=True)
    seen_cats = {}
    result = []
    for c in candidates:
        cat = c['category']
        seen_cats.setdefault(cat, 0)
        if seen_cats[cat] < 2 and len(result) < 8:
            seen_cats[cat] += 1
            result.append(c)
    if len(result) < 4:
        for c in candidates:
            if c not in result and c['category'] in ('本系输出', '高威力'):
                result.append(c)
                if len(result) >= 4:
                    break
    return result

def team_suggestions(weaknesses):
    suggestions = []
    for w_type, mult in weaknesses.items():
        if mult >= 2:
            covers = COVERAGE_MAP.get(w_type, [])
            if covers:
                suggestions.append({
                    'weak_type': get_type_cn(w_type),
                    'weak_mult': mult,
                    'cover_types': [get_type_cn(t) for t in covers[:3]],
                    'reason': (f"队伍弱{get_type_cn(w_type)}(x{mult})，"
                               f"建议搭配 {', '.join([get_type_cn(t) for t in covers[:3]])} 属性队友联防")
                })
    seen = set()
    uniq = []
    for s in suggestions:
        key = s['weak_type']
        if key not in seen:
            seen.add(key)
            uniq.append(s)
    return uniq[:3]

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/pokemon/list')
def pokemon_list():
    df = _dfs['pokemon']
    items = []
    for _, row in df.iterrows():
        en = row['name']
        cn = get_pokemon_cn(en)
        items.append({'en': en, 'cn': cn, 'label': f"{cn} ({en})"})
    return jsonify(items)

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    query = data.get('name', '').strip()
    battle_format = data.get('format', 'doubles')
    if not query:
        return jsonify({'error': '请输入宝可梦名称'}), 400
    poke = get_pokemon_info(query)
    if poke is None:
        return jsonify({'error': f'未找到 "{query}"，请检查名称或尝试英文'}), 404
    type1 = poke['primary_type']
    type2 = poke.get('secondary_type', None)
    if pd.isna(type2) or str(type2).lower() in ('none', 'nan', ''):
        type2 = None
    weaknesses, resistances, immunities = analyze_type_defense(type1, type2)
    moves = recommend_moves(poke, battle_format)
    team = team_suggestions(weaknesses)
    stats = {
        'HP': int(poke['hp']),
        '攻击': int(poke['attack']),
        '防御': int(poke['defense']),
        '特攻': int(poke['special_attack']),
        '特防': int(poke['special_defense']),
        '速度': int(poke['speed'])
    }
    result = {
        'name_en': poke['name'],
        'name_cn': get_pokemon_cn(poke['name']),
        'types': [get_type_cn(type1)] + ([get_type_cn(type2)] if type2 else []),
        'stats': stats,
        'total_stats': sum(stats.values()),
        'weaknesses': [{'type': get_type_cn(k), 'mult': v} for k, v in weaknesses.items()],
        'resistances': [{'type': get_type_cn(k), 'mult': v} for k, v in resistances.items()],
        'immunities': [{'type': get_type_cn(k)} for k in immunities],
        'recommended_moves': moves,
        'team_suggestions': team,
        'format': battle_format
    }
    return jsonify(result)

if __name__ == '__main__':
    load_data()
    print("[系统] 数据加载完成，启动服务...")
    app.run(debug=True, host='0.0.0.0', port=5000)
