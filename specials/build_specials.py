# -*- coding: utf-8 -*-
"""필살기 쇼케이스 v1.0 빌드 스크립트.

python3 specials/build_specials.py
  -> specials/specials-data.js          (엔진이 읽는 데이터)
  -> specs/specials/specials.json        (같은 데이터, 사람이 보는 명세)
  -> specs/specials/PROMPTS_specials.md  (Genspark 프롬프트 전체)
  -> specs/specials/requests/NN_{who}.md (Genspark 대화 하나 = 파일 하나)
  -> specs/motions/motions.json          (planned 에 F4~F6 · R3~R5 시트 추가)
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MJ = os.path.join(ROOT, "specs/motions/motions.json")
M = json.load(open(MJ, encoding="utf-8"))
SHEETS = {s["id"]: s for s in M["sheets"]}
CH = M["characters"]

LANGS = ["ko", "en", "zh", "ja", "uz", "ru", "vi"]
def N(ko, en, zh, ja, uz, ru, vi):
    return dict(zip(LANGS, [ko, en, zh, ja, uz, ru, vi]))

ABBR = {"doctor": "doc", "haru": "asst", "fruitfly": "fly", "jupanbot": "robo", "sia": "sia", "moa": "moa"}

CHARS = {
    "doctor":   {"name": N("박사", "Doctor", "博士", "博士", "Doktor", "Доктор", "Tiến sĩ"), "color": "#7b5cff", "facing": "right", "scale": 1.00,
                 "role": N("해설·사회", "Narrator · host", "解说·主持", "解説・司会", "Izohlovchi · boshlovchi", "Комментатор · ведущий", "Bình luận · dẫn chương trình")},
    "haru":     {"name": N("하루", "Haru", "小春", "ハル", "Haru", "Хару", "Haru"), "color": "#ff6fa8", "facing": "left", "scale": 0.95,
                 "role": N("조수", "Assistant", "助手", "助手", "Yordamchi", "Ассистент", "Trợ lý")},
    "sia":      {"name": N("시아", "Sia", "Sia", "シア", "Sia", "Сия", "Sia"), "color": "#3fc8c0", "facing": "right", "scale": 0.93,
                 "role": N("메이드 인턴", "Maid intern", "女仆实习生", "メイド・インターン", "Xizmatchi amaliyotchi", "Стажёр-горничная", "Thực tập sinh hầu gái")},
    "moa":      {"name": N("모아", "Moa", "Moa", "モア", "Moa", "Моа", "Moa"), "color": "#ffb02e", "facing": "left", "scale": 0.88,
                 "role": N("메이드 인턴", "Maid intern", "女仆实习生", "メイド・インターン", "Xizmatchi amaliyotchi", "Стажёр-горничная", "Thực tập sinh hầu gái")},
    "fruitfly": {"name": N("초파리", "Fruit Fly", "果蝇", "ショウジョウバエ", "Meva pashshasi", "Дрозофила", "Ruồi giấm"), "color": "#e84a5f", "facing": "right", "scale": 0.62,
                 "role": N("연구원 · 의심", "Researcher · doubt", "研究员 · 怀疑", "研究員・疑い", "Tadqiqotchi · shubha", "Исследователь · сомнение", "Nhà nghiên cứu · hoài nghi")},
    "jupanbot": {"name": N("주판봇", "AbaBot", "算盘机器人", "そろばんボット", "AbaBot", "Абабот", "AbaBot"), "color": "#2fbf8f", "facing": "left", "scale": 0.82,
                 "role": N("로봇 · 확신", "Robot · certainty", "机器人 · 确信", "ロボット・確信", "Robot · ishonch", "Робот · уверенность", "Robot · chắc chắn")},
}
ORDER = ["doctor", "haru", "sia", "moa", "fruitfly", "jupanbot"]

# cmd: d df f b db u (forward/back follow the facing). "b*" = hold back about 2 seconds.
# path: step rush arc counter barrage spin projectile rise_dive
# fx:   flame slash wave tray cups beads beams bolt clones dust gold
MOVES = [
 # ---------------- 박사 (오른쪽) ----------------
 {"id": "D5", "who": "doctor", "cmd": ["d", "df", "f"], "btn": "HP", "path": "step", "hit": 4, "keys": [1, 3, 4, 6], "fx": "flame", "color": "#9b6cff",
  "name": N("특이값 분해 참", "Singular Value Chop", "奇异值分解手刀", "特異値分解チョップ", "Singulyar qiymat zarbasi", "Удар сингулярного разложения", "Chặt phân rã giá trị kỳ dị"),
  "desc": {"ko": "보라 불꽃을 모아 한 번에 내리친다. 큰 줄기만 남기고 잘라 내는 특이값 분해처럼.", "en": "Gathers a purple flame and chops once, keeping only the main parts like a singular value decomposition."},
  "show": "gathering a purple flame in the right hand, raising the open hand high, stepping in, chopping straight down with the open hand, holding the finished pose",
  "impact": "a big purple and white star-shaped impact burst in front of the final chop, with small pixel sparks flying out"},
 {"id": "D6", "who": "doctor", "cmd": ["b*", "f"], "btn": "HP", "path": "projectile", "hit": 4, "keys": [1, 3, 4, 6], "fx": "wave", "color": "#5ab8ff",
  "name": N("브로드캐스트 웨이브", "Broadcast Wave", "广播波", "ブロードキャスト・ウェーブ", "Broadcast to'lqini", "Волна бродкастинга", "Sóng broadcast"),
  "desc": {"ko": "작은 손바닥 기운이 넓게 퍼지는 파동이 된다. 작은 배열이 큰 배열로 퍼지는 브로드캐스팅처럼.", "en": "A small palm blast spreads into a wide wave, like broadcasting a small array across a big one."},
  "show": "crouching to gather energy, pushing both palms forward, releasing the blast, holding both palms out",
  "impact": "three widening sky-blue arc waves flying forward from the palms, the farthest one breaking into a light blue burst"},
 {"id": "D7", "who": "doctor", "cmd": ["d", "db", "b"], "btn": "LP", "path": "counter", "hit": 5, "keys": [2, 4, 5, 7], "fx": "gold", "color": "#ffc34d",
  "name": N("역전파 카운터", "Backprop Counter", "反向传播反击", "逆伝播カウンター", "Teskari tarqalish qarshi zarbasi", "Контрудар обратного распространения", "Phản đòn lan truyền ngược"),
  "desc": {"ko": "맞은 만큼 거꾸로 되돌려 준다. 오차를 뒤로 보내 고치는 역전파처럼.", "en": "Sends the hit back the way it came, like backpropagation sending the error backward."},
  "show": "guarding with crossed arms, sliding one step back, a golden glow flashing on the arms, lunging forward with a straight counter punch",
  "impact": "a golden ring-shaped shockwave and a gold star burst at the fist"},
 # ---------------- 하루 (왼쪽) ----------------
 {"id": "A5", "who": "haru", "cmd": [], "btn": "LP", "rep": True, "path": "barrage", "hit": 3, "keys": [1, 3, 5, 7], "fx": "dust", "color": "#ff6fa8",
  "name": N("원-핫 연타", "One-Hot Barrage", "独热连打", "ワンホット連打", "One-hot ketma-ket zarbasi", "Шквал one-hot", "Liên hoàn one-hot"),
  "desc": {"ko": "한 번에 주먹 하나만 앞으로. 한 자리만 1인 원-핫 인코딩처럼.", "en": "Only one fist forward at a time, like one-hot encoding with a single 1."},
  "show": "stepping in, rapid alternating straight punches with one fist forward at a time, the final punch fully extended",
  "impact": "many small pink star-shaped hit sparks in a row in front of the fists, the last one bigger"},
 {"id": "A6", "who": "haru", "cmd": ["d", "df", "f"], "btn": "HK", "path": "arc", "hit": 4, "keys": [1, 2, 4, 5, 6], "fx": "slash", "color": "#ff8a3d",
  "name": N("경사하강 킥", "Gradient Descent Kick", "梯度下降踢", "勾配降下キック", "Gradiyent tushish tepkisi", "Удар градиентного спуска", "Cú đá hạ gradient"),
  "desc": {"ko": "높이 뛰어 비탈을 따라 내려오며 찬다. 기울기를 따라 내려가는 경사하강법처럼.", "en": "Jumps high and kicks while sliding down a slope, like gradient descent following the slope."},
  "show": "running up, jumping high, tucking in the air, a diagonal flying kick going downward, landing on one knee",
  "impact": "a large orange and yellow spiky impact burst at the kicking foot, with a curved orange motion trail along the jump path"},
 {"id": "A10", "who": "haru", "cmd": ["d", "db", "b"], "btn": "LP", "path": "counter", "hit": 5, "keys": [2, 4, 5, 7], "fx": "gold", "color": "#ffc34d",
  "name": N("역전파 카운터", "Backprop Counter", "反向传播反击", "逆伝播カウンター", "Teskari tarqalish qarshi zarbasi", "Контрудар обратного распространения", "Phản đòn lan truyền ngược"),
  "desc": {"ko": "막고, 물러섰다가, 받은 힘을 그대로 돌려준다.", "en": "Guards, steps back, then returns the force it received."},
  "show": "guarding, sliding one step back, a golden glow on the arms, lunging forward with a counter palm strike",
  "impact": "a golden ring-shaped shockwave and a gold star burst at the hand"},
 # ---------------- 시아 (오른쪽) ----------------
 {"id": "S5", "who": "sia", "cmd": ["d", "df", "f"], "btn": "HK", "path": "rush", "hit": 5, "keys": [1, 3, 5, 7], "fx": "slash", "color": "#3fc8c0",
  "name": N("결측치 걸레질", "Missing-Value Mop", "缺失值擦地", "欠損値ぞうきんがけ", "Yetishmayotgan qiymat lattasi", "Швабра пропусков", "Lau sạch giá trị thiếu"),
  "desc": {"ko": "낮게 미끄러지며 빈 곳을 닦아 낸다. 비어 있는 값을 정리하는 결측치 처리처럼.", "en": "Slides low and wipes the empty spots clean, like handling missing values."},
  "show": "pulling a white cleaning cloth from the apron, crouching low, sliding forward with a long sweeping wipe, spinning once, the cloth fully extended",
  "impact": "a long teal sweeping arc along the floor and a teal and white burst at the end of the cloth, small clean sparkles"},
 {"id": "S6", "who": "sia", "cmd": ["f", "d", "df"], "btn": "HP", "path": "projectile", "hit": 5, "keys": [1, 3, 5, 7], "fx": "tray", "color": "#9fb3d1",
  "name": N("정규화 쟁반 돌리기", "Normalization Tray Spin", "归一化托盘旋转", "正規化トレイ回し", "Normallashtirish patnisi aylanishi", "Нормализующий поднос", "Khay chuẩn hóa xoay"),
  "desc": {"ko": "쟁반을 고르게 돌려 날린다. 값의 크기를 고르게 맞추는 정규화처럼.", "en": "Spins a tray evenly and throws it, like normalization evening out the scale of values."},
  "show": "holding a round silver tray, spinning it on one finger, winding up, throwing the spinning tray forward, catching it again",
  "impact": "the spinning silver tray flying forward with circular silver motion rings, a silver-white burst where it strikes"},
 {"id": "S7", "who": "sia", "cmd": ["d", "db", "b"], "btn": "LP", "path": "counter", "hit": 5, "keys": [2, 4, 5, 7], "fx": "gold", "color": "#ffc34d",
  "name": N("역전파 카운터", "Backprop Counter", "反向传播反击", "逆伝播カウンター", "Teskari tarqalish qarshi zarbasi", "Контрудар обратного распространения", "Phản đòn lan truyền ngược"),
  "desc": {"ko": "차분하게 받아 넘기고 한 번에 되돌린다.", "en": "Calmly parries, then returns it in one move."},
  "show": "a calm guard, a small step back, a golden glow on the hands, a quick forward counter strike",
  "impact": "a golden ring-shaped shockwave and a gold star burst at the hand"},
 # ---------------- 모아 (왼쪽) ----------------
 {"id": "M5", "who": "moa", "cmd": [], "btn": "LP", "rep": True, "path": "barrage", "hit": 4, "keys": [1, 3, 5, 6], "fx": "dust", "color": "#ffd23f",
  "name": N("이상치 먼지털이", "Outlier Duster", "异常值掸子", "外れ値はたき", "Chetlanma chang supurgichi", "Метёлка выбросов", "Chổi phủi giá trị ngoại lai"),
  "desc": {"ko": "튀어나온 먼지만 골라 털어 낸다. 혼자 동떨어진 이상치를 찾아내는 것처럼.", "en": "Dusts off only the specks that stick out, like spotting outliers."},
  "show": "pulling out a fluffy feather duster, twirling it, rapid dusting swipes high and low, one big final flick",
  "impact": "a cloud of small yellow sparkles and dust puffs in front of the duster, one bigger yellow star burst at the final flick"},
 {"id": "M6", "who": "moa", "cmd": ["d", "df", "f"], "btn": "HP", "path": "projectile", "hit": 5, "keys": [1, 3, 5, 7], "fx": "cups", "color": "#ff9fb8",
  "name": N("배치 서빙", "Batch Serving", "批量上菜", "バッチ・サービング", "Partiyali xizmat", "Пакетная подача", "Phục vụ theo lô"),
  "desc": {"ko": "찻잔을 한 번에 여러 개씩 내보낸다. 데이터를 묶음으로 보내는 배치처럼.", "en": "Serves several teacups at once, like sending data in batches."},
  "show": "holding a tray with three teacups, stepping forward, sliding the cups forward one batch at a time, a polite bow",
  "impact": "three small pink teacups flying forward in a neat row with soft pink trails, a pink and cream burst where they land"},
 {"id": "M7", "who": "moa", "cmd": ["d", "db", "b"], "btn": "LP", "path": "counter", "hit": 5, "keys": [2, 4, 5, 7], "fx": "gold", "color": "#ffc34d",
  "name": N("역전파 카운터", "Backprop Counter", "反向传播反击", "逆伝播カウンター", "Teskari tarqalish qarshi zarbasi", "Контрудар обратного распространения", "Phản đòn lan truyền ngược"),
  "desc": {"ko": "깜짝 놀라 물러섰다가 용기를 내 되돌려 준다.", "en": "Jumps back in surprise, then bravely returns the hit."},
  "show": "a surprised guard, a hop back, a golden glow on the hands, a brave forward counter push",
  "impact": "a golden ring-shaped shockwave and a gold star burst at the hands"},
 # ---------------- 초파리 (오른쪽, 새 시트 F4~F6) ----------------
 {"id": "F4", "who": "fruitfly", "new": True, "stand_in": "F1", "cmd": ["d", "df", "f"], "btn": "LK", "path": "rush", "hit": 5, "keys": [1, 3, 5, 7], "fx": "clones", "color": "#e84a5f",
  "name": N("드롭아웃 분신술", "Dropout Clones", "丢弃分身术", "ドロップアウト分身", "Dropout klonlari", "Дропаут-клоны", "Phân thân dropout"),
  "desc": {"ko": "분신 몇 개가 아무렇게나 꺼지며 돌진한다. 뉴런 몇 개를 꺼 두고 학습하는 드롭아웃처럼.", "en": "Dashes with clones that randomly blink out, like dropout switching off some neurons while training."},
  "show": "buzzing the wings, dashing forward low, leaving faint see-through copies of itself behind, some copies fading out, a quick kick",
  "impact": "a red and white star burst at the kicking foot, half-transparent afterimage copies of the fruit fly along the dash",
  "sheet_seq": "buzz the wings, lean forward, dash forward toward the RIGHT low to the ground, keep dashing, a quick flying kick toward the RIGHT with one leg, land, wings flutter, stand"},
 {"id": "F5", "who": "fruitfly", "new": True, "stand_in": "F2", "cmd": ["b", "db", "d", "df", "f"], "btn": "HP", "path": "projectile", "hit": 4, "keys": [1, 3, 4, 6], "fx": "beams", "color": "#ff3b5c",
  "name": N("겹눈 교차검증 빔", "Compound-Eye Cross-Validation Beam", "复眼交叉验证光束", "複眼クロスバリデーション・ビーム", "Murakkab ko'z kross-validatsiya nuri", "Луч кросс-валидации фасеточных глаз", "Tia kiểm định chéo mắt kép"),
  "desc": {"ko": "겹눈에서 가는 빛 다섯 줄을 차례로 쏜다. 데이터를 다섯 번 나눠 확인하는 교차검증처럼.", "en": "Fires five thin beams one after another, like checking a model five times in cross-validation."},
  "show": "adjusting the helmet, the big red compound eyes glowing, leaning forward, five thin red beams shooting forward from the eyes, recovering",
  "impact": "five thin parallel red light beams flying forward, a red and white burst where the beams meet",
  "sheet_seq": "adjust the helmet with one hand, the big red compound eyes start glowing, lean forward toward the RIGHT, eyes glow brightest, hold the pose, glow fades, step back, stand"},
 {"id": "F6", "who": "fruitfly", "new": True, "stand_in": "F3", "cmd": ["f", "d", "df"], "btn": "HK", "path": "rise_dive", "hit": 6, "keys": [1, 3, 4, 5, 7], "fx": "slash", "color": "#4a8cff",
  "name": N("가설 검정 급강하", "Hypothesis-Test Dive", "假设检验俯冲", "仮説検定ダイブ", "Gipoteza tekshiruvi sho'ng'ishi", "Пике проверки гипотез", "Bổ nhào kiểm định giả thuyết"),
  "desc": {"ko": "높이 떠올라 살핀 뒤 한 지점으로 내리꽂는다. 의심을 확인하고 결론을 내리는 가설 검정처럼.", "en": "Rises to look around, then dives at one spot, like a hypothesis test checking a doubt before concluding."},
  "show": "crouching, flying straight up with fast wings, pausing high to look down, diving diagonally forward feet first, landing in a ready stance",
  "impact": "a blue spiky impact burst at the landing point and a blue motion trail along the dive",
  "sheet_seq": "crouch, fly straight up with fast wings, hover high looking down, start a diagonal dive toward the RIGHT feet first, dive kick toward the RIGHT, land, wings fold, stand"},
 # ---------------- 주판봇 (왼쪽, 새 시트 R3~R5) ----------------
 {"id": "R3", "who": "jupanbot", "new": True, "stand_in": "R1", "cmd": ["d", "df", "f"], "btn": "LP", "path": "projectile", "hit": 4, "keys": [1, 3, 4, 6], "fx": "beads", "color": "#b5651d",
  "name": N("주판알 미니배치 난사", "Abacus Mini-Batch Volley", "算珠小批量连射", "そろばん玉ミニバッチ連射", "Cho't donalari mini-partiya o'qi", "Залп мини-батча из костяшек", "Loạt bắn mini-batch hạt bàn tính"),
  "desc": {"ko": "주판알을 몇 개씩 묶어 연달아 튕긴다. 데이터를 작은 묶음으로 나눠 보내는 미니배치처럼.", "en": "Flicks abacus beads a few at a time, like sending data in small mini-batches."},
  "show": "raising the wooden abacus, aiming it forward, flicking beads forward in small groups, the screen face grinning",
  "impact": "groups of small round red-brown beads flying forward in short bursts, small brown pixel sparks where they hit",
  "sheet_seq": "raise the wooden abacus, aim it toward the LEFT, flick beads toward the LEFT with one hand, flick again, flick again, the screen face grinning, lower the abacus, idle"},
 {"id": "R4", "who": "jupanbot", "new": True, "stand_in": "R1", "cmd": ["b*", "f"], "btn": "HK", "path": "rush", "hit": 6, "keys": [1, 3, 5, 6, 8], "fx": "slash", "color": "#2fbf8f",
  "name": N("과적합 무한궤도 돌진", "Overfit Tread Rush", "过拟合履带冲锋", "過学習キャタピラ突進", "Ortiqcha moslashuv zanjir hujumi", "Таран переобучения на гусеницах", "Lao xích quá khớp"),
  "desc": {"ko": "한 길로만 너무 세게 달리다 멈추지 못한다. 연습 문제에만 너무 맞춘 과적합처럼.", "en": "Charges down one path too hard to stop, like overfitting to the practice data."},
  "show": "revving the tank treads in place, leaning forward, charging forward at full speed, ramming, skidding to a stop and wobbling",
  "impact": "a mint green ram burst at the front, dust clouds and tread marks behind",
  "sheet_seq": "rev the tank treads in place, lean forward toward the LEFT, charge toward the LEFT, keep charging, ram forward toward the LEFT, skid, wobble, recover"},
 {"id": "R5", "who": "jupanbot", "new": True, "stand_in": "R2", "cmd": ["d", "d"], "btn": "HP", "path": "spin", "hit": 5, "keys": [1, 3, 5, 7], "fx": "bolt", "color": "#ffd23f",
  "name": N("확신 100% 안테나 낙뢰", "Antenna Bolt of 100% Certainty", "100%确信天线落雷", "確信100%アンテナ落雷", "100% ishonch antenna chaqmog'i", "Молния 100% уверенности", "Sét ăng-ten chắc chắn 100%"),
  "desc": {"ko": "확신에 찬 안테나가 번개를 부른다. 너무 확신하면 엉뚱한 곳에 떨어지기도 한다.", "en": "Its over-confident antenna calls lightning, which sometimes lands in the wrong place."},
  "show": "raising both arms, the antenna bead glowing, a lightning bolt coming down, the screen face proud, then dizzy",
  "impact": "a bright yellow zigzag lightning bolt striking the ground in front, a yellow and white burst on the ground",
  "sheet_seq": "raise both arms, the antenna bead glows, lean back proudly, arms high, lightning pose with the antenna, screen face proud, screen face dizzy, recover"},
]

STYLE_SHOW = ("16-bit RPG pixel art, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, "
              "bright saturated effect colors with a few white highlight pixels, no text, no letters, no numbers, no arrows, no symbols, no labels, "
              "no signature, no watermark, no logo, no other characters, no audience, no scenery.")
STYLE_SHEET = ("16-bit RPG pixel art sprite sheet, crisp pixels, no anti-aliasing blur, bold dark outline (#1d1a22), 2-3 step cel shading with a tiny highlight, "
               "full body, same character scale and same ground line in every frame, every frame inside its own equal grid cell with empty margin, "
               "nothing crossing cell borders, flat solid plain medium gray background (#9e9e9e) with no gradient, no floor, no shadow, no scenery, "
               "no text, no letters, no numbers, no labels, no logo, no watermark, no extra visual effects beyond what is described, no motion lines, no speed lines.")

def look(who):
    c = CH[who]
    return c["look_en"], c["rule"]

def showcase_prompt(m):
    lk, rule = look(m["who"])
    face = CHARS[m["who"]]["facing"]
    DIR = face.upper()
    n = len(m["keys"])
    if face == "right":
        travel = "from the lower left toward the right"
        empty = "top-left"
    else:
        travel = "from the lower right toward the left"
        empty = "top-right"
    return (
        f"Pixel art special-move showcase illustration of one original character: {lk}. "
        f"One single wide image, not a sprite sheet and not a grid, aspect ratio 16:9. "
        f"The same character appears {n} times as a time-lapse of one special move ({m['name']['en']}): {m['show']}. "
        f"The poses are spread {travel}, slightly overlapping like a motion sequence, each later pose a little more dynamic. "
        f"IMPORTANT: the character faces {DIR} in every pose (the attacking hand, leg or prop reaches to the {DIR}). Do not mirror. "
        f"Between the poses: soft curved motion trails and speed swooshes in the character's colors. Effect: {m['impact']}. "
        f"Background: plain warm beige paper texture (#e8dcc4), soft round ground shadows only under poses that touch the ground. "
        f"Leave the {empty} quarter of the image completely empty (a command input will be added there later by code). "
        f"Same face, same proportions, same colors in every pose; only the pose changes. {rule} {STYLE_SHOW}"
    )

def sheet_prompt(m):
    lk, rule = look(m["who"])
    face = CHARS[m["who"]]["facing"]
    DIR = face.upper()
    rule = rule.replace("Never mirror the character.", "").strip()
    return (
        f"Pixel art sprite sheet of one original character: {lk}, side view (3/4 toward the viewer). "
        f"IMPORTANT: the character faces {DIR} in every frame (looking toward the {face} edge of the image, the attack reaches to the {DIR}). "
        f"Do not mirror. Grid 4 columns x 2 rows, aspect ratio 16:9. special: {m['name']['en'].lower()}, 8 frames, read left to right then top to bottom: "
        f"{m['sheet_seq']}. Same face, same proportions, same colors in every frame; only the pose changes. {rule} Never mirror the character. {STYLE_SHEET}"
    )

def frames_of(sid, who):
    s = SHEETS.get(sid)
    if s and s.get("frames"):
        return s["frames"], s["frame_size"], s.get("ground_y", s["frame_size"][1])
    return [f"images/motions/{who}/{sid}_f{i:02d}.webp" for i in range(1, 9)], None, None

out_moves = []
for m in MOVES:
    who = m["who"]
    face = CHARS[who]["facing"]
    o = {k: m[k] for k in ("id", "who", "cmd", "btn", "path", "hit", "keys", "fx", "color", "name", "desc")}
    o["rep"] = bool(m.get("rep"))
    o["facing"] = face
    o["showcase"] = f"images/specials/{who}/{m['id']}_showcase.webp"
    o["prompt_showcase"] = showcase_prompt(m)
    if m.get("new") and m["id"] in SHEETS:
        # 새 시트가 들어온 뒤: 기존 시트처럼 쓴다
        o["sheet"] = m["id"]
        fr, sz, gy = frames_of(m["id"], who)
        o["frames"], o["frame_size"], o["ground_y"] = fr, sz, gy
        o["prompt_sheet"] = sheet_prompt(m)
        o["sheet_seq"] = m["sheet_seq"]
    elif m.get("new"):
        o["sheet"] = m["id"]
        o["frames"] = [f"images/motions/{who}/{m['id']}_f{i:02d}.webp" for i in range(1, 9)]
        si, sz, gy = frames_of(m["stand_in"], who)
        o["stand_in"] = {"sheet": m["stand_in"], "frames": si, "frame_size": sz, "ground_y": gy}
        o["frame_size"] = None
        o["prompt_sheet"] = sheet_prompt(m)
        o["sheet_seq"] = m["sheet_seq"]
    else:
        o["sheet"] = m["id"]
        fr, sz, gy = frames_of(m["id"], who)
        o["frames"], o["frame_size"], o["ground_y"] = fr, sz, gy
    o["refs"] = [f"images/{who}/E13_neutral.png", f"images/_sheets/motion/{(m['id'] if m['id'] in SHEETS else (m.get('stand_in') or m['id']))}_{ABBR[who]}.png"]
    out_moves.append(o)

DATA = {"version": "1.0", "date": "2026-11-30", "langs": LANGS, "order": ORDER, "chars": CHARS, "moves": out_moves}

# 1) 엔진 데이터
js = "/* 필살기 쇼케이스 데이터 v1.0 — specials/build_specials.py 가 만든다. 손으로 고치지 말 것. */\nwindow.SPX_DATA=" + json.dumps(DATA, ensure_ascii=False, separators=(",", ":")) + ";\n"
open(os.path.join(ROOT, "specials/specials-data.js"), "w", encoding="utf-8").write(js)
json.dump(DATA, open(os.path.join(ROOT, "specs/specials/specials.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 2) 프롬프트 문서
ARW = {"right": {"d": "↓", "df": "↘", "f": "→", "b": "←", "db": "↙", "u": "↑", "b*": "← (모으기)"},
       "left":  {"d": "↓", "df": "↙", "f": "←", "b": "→", "db": "↘", "u": "↑", "b*": "→ (모으기)"}}
BTN = {"LP": "약손", "HP": "강손", "LK": "약발", "HK": "강발"}
def cmd_ko(m):
    if m.get("rep"):
        return f"{BTN[m['btn']]} 연타"
    a = ARW[CHARS[m['who']]['facing']]
    return " ".join(a[c] for c in m["cmd"]) + " + " + BTN[m["btn"]]

FACE_KO = {"right": "오른쪽", "left": "왼쪽"}
head = """# 필살기 쇼케이스 · Genspark 이미지 프롬프트 (v1.0, 2026-11-30)

캐릭터 6명 × 필살기 3개 = **18개**. 필살기마다 두 화면을 씁니다.

| 화면 | 무엇 | 그림 |
|---|---|---|
| 필살기 화면 | 한 장에 핵심 자세 4~5개를 시간 순서로 늘어놓고, 궤적·충격 효과를 그린 쇼케이스 | **Genspark로 새로 만든다** (`images/specials/{캐릭터}/{ID}_showcase.webp`) |
| 동적 화면 | 동작 시트 프레임 8장을 궤적을 따라 움직이며 잔상·충격 효과를 코드로 그린다 | 기존 프레임 사용. 초파리·주판봇은 새 시트 F4~F6 · R3~R5를 만든다 |

## 쓰는 법
1. **Genspark 대화 하나 = 요청문 파일 하나**(`requests/` 폴더, 캐릭터당 1개). 같은 캐릭터 3장을 한 대화에서 차례로 만든다.
2. 대화를 시작할 때 각 프롬프트 아래의 **첨부할 참고 그림**을 함께 올린다. 방향이 맞는 시트를 넣어야 방향이 흔들리지 않는다.
3. 커맨드 입력(화살표·버튼)은 그림에 넣지 않는다. 페이지가 그림 위 빈 모서리에 코드로 얹는다. 그래서 프롬프트가 한쪽 위 모서리를 비우게 한다.
4. 받은 그림은 16:9 → **1600×900 WebP**로 줄여 `images/specials/{캐릭터}/{ID}_showcase.webp` 이름으로 넣는다. 넣기만 하면 페이지가 자동으로 바꿔 보여 준다(없으면 프레임으로 합성한 임시 화면).
5. 처음 받은 참고 그림(다른 작가의 팬아트)은 **첨부하지 않는다**. 구성(시간 순서 자세 + 궤적 + 충격 효과 + 커맨드 표기)만 글로 옮겼다. 다른 작품의 캐릭터·의상·이름이 나오면 다시 만든다.
6. 같은 대화에서 다음 장으로 넘어갈 때 구도가 앞 장을 따라가면 `Keep the same character, new move:` 로 시작해 붙인다.

## 커맨드 읽는 법
화살표는 캐릭터가 **보는 쪽 기준**입니다. 오른쪽을 보는 박사·시아·초파리는 앞 = →, 왼쪽을 보는 하루·모아·주판봇은 앞 = ←. `(모으기)`는 그 방향을 약 2초 누르고 있다가 반대로 넣는다는 뜻. 약손·강손·약발·강발은 약한/강한 손 공격·발 공격.

"""
lines = [head, "## 한눈에 보기\n", "| ID | 캐릭터 | 필살기 | 커맨드 | 보는 쪽 | 필살기 화면 | 동적 화면 프레임 |", "|---|---|---|---|---|---|---|"]
for o, m in zip(out_moves, MOVES):
    fr = f"{o['id']} 새 시트 (1.3)" if m.get("new") else f"{o['id']} 기존"
    lines.append(f"| {o['id']} | {CHARS[o['who']]['name']['ko']} | {o['name']['ko']} | {cmd_ko(m)} | {FACE_KO[o['facing']]} | 만들기 | {fr} |")
lines.append("")

req_no = 0
for who in ORDER:
    req_no += 1
    ms = [(o, m) for o, m in zip(out_moves, MOVES) if o["who"] == who]
    cname = CHARS[who]["name"]["ko"]
    req = [f"# Genspark 요청 {req_no:02d} · {cname} 필살기 화면 3장" + (" + 동작 시트 3장" if ms[0][1].get("new") else ""),
           "", f"- 대화 하나에서 차례로 만든다. 그림 크기 16:9. 첨부: 아래 각 항목의 참고 그림.",
           "- 그림 안에 글자·화살표·숫자를 넣지 않는다(커맨드는 페이지가 코드로 얹는다).", ""]
    lines.append(f"## {req_no:02d}. {cname} ({CHARS[who]['name']['en']}) · 보는 쪽 {FACE_KO[CHARS[who]['facing']]}\n")
    for o, m in ms:
        block = [f"### {o['id']} · {o['name']['ko']} ({o['name']['en']})",
                 f"- 커맨드: **{cmd_ko(m)}** · 동작: {o['desc']['ko']}",
                 f"- 저장 이름: `{o['showcase']}`",
                 f"- 첨부할 참고 그림: " + ", ".join(f"`{r}`" for r in o["refs"]) + (" (초파리·주판봇 시트는 생김새 참고용 — 방향은 따르지 말 것)" if m.get("new") else ""),
                 "", "```", o["prompt_showcase"], "```", ""]
        lines += block; req += block
    if ms[0][1].get("new"):
        lines.append(f"#### {cname} 새 동작 시트 (동적 화면용, 4×2 = 8프레임)\n")
        req += [f"## {cname} 새 동작 시트 (동적 화면용)", "", "필살기 화면 3장을 다 만든 뒤 같은 대화에서 이어서 만든다. 받은 시트는 `images/_sheets/motion/{시트}_" + ABBR[who] + ".png`로 저장하고, 프레임을 잘라 `images/motions/" + who + "/{시트}_fNN.webp`로 넣으면 동적 화면이 임시 프레임 대신 새 프레임을 쓴다.", ""]
        for o, m in ms:
            block = [f"##### {o['id']} 시트 · {o['name']['ko']}", f"- 저장 이름: `images/_sheets/motion/{o['id']}_{ABBR[who]}.png`", "", "```", o["prompt_sheet"], "```", ""]
            lines += block; req += block
    open(os.path.join(ROOT, f"specs/specials/requests/{req_no:02d}_{who}.md"), "w", encoding="utf-8").write("\n".join(req))
open(os.path.join(ROOT, "specs/specials/PROMPTS_specials.md"), "w", encoding="utf-8").write("\n".join(lines))

# 3) motions.json planned (초파리·주판봇 새 시트)
planned = [p for p in M.get("planned", []) if p.get("id") not in {o["id"] for o in out_moves}]
for o, m in zip(out_moves, MOVES):
    if not m.get("new") or m["id"] in SHEETS:
        continue
    key = {"fruitfly": "fly", "jupanbot": "robo"}[o["who"]]
    planned.append({"since": "1.3", "id": o["id"], "who": o["who"], "key": f"{key}_fight_{o['id'].lower()}",
                    "title": "필살기 · " + o["name"]["ko"], "facing": o["facing"], "grid": [2, 4], "n": 8,
                    "seg": {"_".join(o["name"]["en"].lower().replace("%", "").replace("-", " ").split()[:3]): [1, 8]}, "mirrors": o["stand_in"]["sheet"],
                    "use": "필살기 쇼케이스 동적 화면 (specials/) — 지금은 " + o["stand_in"]["sheet"] + " 프레임으로 임시 재생",
                    "sheet": f"images/_sheets/motion/{o['id']}_{key}.png", "prompt_en": o["prompt_sheet"]})
M["planned"] = planned
json.dump(M, open(MJ, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("moves", len(out_moves), "planned", len(planned))
