# -*- coding: utf-8 -*-
"""Steel page engine: measuring, line breaks, fitting, pictures. Python 3 standard library only.

An agent writes pages.json (layout name + content). This package measures the text, picks sizes and line breaks, arranges however
many items there are and returns finished slide sections. When something cannot fit or a field is wrong it stops and says which page,
which field and what to do. Never edit the generated HTML by hand.
"""
import base64, difflib, html, json, math, os, re, struct
import steel_cutout as cutout
HERE = os.path.dirname(os.path.abspath(__file__)); MET = json.load(open(f'{HERE}/steel_metrics.json', encoding='utf-8'))
E = ' data-edit="true"'
class Stop(Exception): pass

# ------------------------------------------------------------------ text: measuring, breaking, fitting. f is the metrics key: zh400, zh700, en400, en700
HAN = re.compile(r'[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]')
CLOSE, OPEN = '，。、；：！？）》」』】”’…—,.;:!?)]}%', '（《「『【“‘([{'
def adv(ch, f): w = MET[f].get(ch); return w if w is not None else 1.1 if HAN.match(ch) else .62
def width(s, f, size, ls=0): return sum(adv(c, f)+ls for c in s)*size*1.004
def tokens(s):
    out = []
    for t in re.findall(r'\s+|[A-Za-z0-9À-ÿ$€£¥@#&\'’.,:/+\-–%×°]+|.', s, re.S):
        if t.isspace(): out.append(' '); continue
        if out and out[-1] != ' ' and (t[0] in CLOSE or out[-1][-1] in OPEN): out[-1] += t
        else: out.append(t)
    return out
def _lines(tk, f, size, w, ls):
    ln, cur = [], ''
    for t in tk:
        if t == ' ' and not cur: continue
        if cur and width((cur+t).rstrip(), f, size, ls) > w: ln.append(cur.rstrip()); cur = '' if t == ' ' else t
        else: cur += t
        if width(cur.rstrip(), f, size, ls) > w: return None      # one unbreakable piece is wider than the box
    return ln+[cur.rstrip()] if cur.strip() else ln
def _short(s): b = re.sub('['+re.escape(CLOSE+OPEN)+r'\s]', '', s); return len(b) <= 2 if HAN.search(s) else len(s.split()) == 1
PUNCT = '，。；：！？、,.;:!?”'; BEFORE = '她他它我你您咱在和跟与把被从就都也还再才又让给用为比等向对要会能'; NOTBEFORE = '的了着过们吗呢吧地得个只次年月日天件位岁元号楼层家条场本人'; NOTAFTER = '一二三四五六七八九十百千两几每这那第各不没很最更太'
WORDS = set('''模具 接头 防护 消防 通道 叉车 车间 班组 隐患 整改 事件 漏油 滑倒 图书 科学 子女 家长 父母 奶奶 爷爷 会员 教练 药盒 铃声 字号 按钮 硬件 预约 续费 营收 投诉 团体 代设 提醒 设置 选项 改版 访谈 现在 以后 以前 之前 之后 今天 明天 昨天 今年 明年 去年 每天 每周 每月 每年 时候 时间 早上 上午 中午 下午 晚上 周末 周一 周二 周三 周四 周五 周六 周日 春天 夏天 秋天 冬天 小时 分钟 半年 全年 年底 年初 月底 当天 当时 最后 最近 最好 提前 现场 开场 进门 进货 最多 最少 首先 然后 同时 随时 及时 马上 已经 正在 曾经 一直 一起 一样 一定 一共 一般 一次 一点 一下 一些 一切 一边 第一 第二 第三
什么 怎么 怎样 为什 哪里 哪儿 这里 那里 这儿 那儿 这个 那个 这些 那些 这样 那样 这么 那么 多少 几个 任何 所有 全部 每个 每位 大家 我们 你们 他们 她们 它们 自己 别人 有人 没人 老人 孩子 小孩 朋友 同事 同学 家人 邻居 客人 客户 用户 顾客 老板 老师 学生 医生 护士 病人 工人 员工 新人 团队 部门 公司 门店 商家 店长 经理 主管 总监 领导 专家 嘉宾 主持 媒体 记者
因为 所以 但是 可是 而且 并且 或者 如果 虽然 不过 只要 只有 除了 为了 由于 对于 关于 根据 按照 通过 经过 以及 还是 还有 就是 只是 不是 都是 也是 不要 不能 不会 不用 不再 不同 不够 没有 没用 可以 可能 能够 应该 应当 必须 需要 愿意 希望 想要 知道 觉得 认为 相信 记住 记得 忘记 看见 看到 听见 听到 找到 拿到 收到 做到 得到 想到 遇到 碰到 感到 达到 提到
工作 生活 学习 学校 上班 下班 加班 开会 会议 发布 布会 活动 项目 产品 服务 市场 销售 运营 设计 开发 测试 上线 推广 品牌 内容 文章 视频 图片 照片 数据 数字 信息 系统 平台 软件 工具 功能 流程 标准 方案 计划 目标 任务 问题 办法 方法 方式 原因 结果 效果 影响 机会 风险 成本 利润 收入 预算 价格 费用 订单 合同 发票 款项 付款 报告 总结 分析 研究 调查 反馈 意见 建议 需求 体验 质量 效率 速度 安全 健康 环境 社区 城市 国家 世界 中国 地方 地区 地址 位置 房子 房间 客厅 厨房 门口 楼上 楼下 屋顶 花园 街上 路上 网上 线上 线下 身上 手上 桌上 墙上
东西 事情 故事 名字 手机 电脑 电话 钥匙 衣服 早饭 午饭 晚饭 吃饭 喝茶 热茶 水果 面包 咖啡 蛋糕 帮忙 帮助 支持 合作 沟通 交流 讨论 分享 参加 参与 开始 结束 继续 完成 实现 提高 提升 增加 减少 改变 改进 优化 解决 处理 管理 组织 安排 准备 选择 决定 确认 检查 保证 保持 坚持 努力 关注 重视 发现 发展 成长 成为 变成 作为 使用 利用 提供 建立 创造 打开 关掉 关上 留下 离开 回来 回家 进来 出来 出去 出现 起来 下来 下去 过来 过去 上来 上去 陌生 熟悉 温暖 安静 简单 复杂 容易 困难 重要 主要 关键 基本 清楚 明白 认真 仔细 特别 非常 十分 真正 其实 当然 确实 尤其 甚至 几乎 大约 左右 经常 常常 往往 总是 永远 从来 终于 突然 慢慢 渐渐 好好 满意 高兴 快乐 开心 幸福 辛苦 感谢 谢谢 欢迎 祝贺 恭喜 作业 作品 作者 写作 读书 看书 讲故 讲述 介绍 说明 说话 表达 描述 展示 展览 比赛 冠军 排名 报名 签到 路线 方向 阶段 步骤 整套 一套 价值 能力 经验 技术 科技 智能 机器 人工 自动 手工 材料 设备 工厂 仓库 物流 快递 发货 库存 供应 采购 招聘 培训 考试 课程 教育 医院 门诊 银行 政府 政策 法律 规定 制度 文化 历史 艺术 音乐 电影 游戏 运动 旅行 天气 太阳 月亮 星星 下雨 乌鲁 北京 上海 天津 重庆 广州 深圳 成都 杭州 武汉 西安 南京 苏州 郑州 长沙 青岛 济南 沈阳 大连 哈尔 长春 合肥 福州 厦门 南昌 昆明 贵阳 南宁 海口 三亚 太原 兰州 西宁 银川 拉萨 宁波 无锡 佛山 东莞 珠海 温州 烟台 徐州 常州 桂林 洛阳 香港 澳门 台湾 台北 广东 广西 浙江 江苏 四川 湖北 湖南 河北 河南 山东 山西 陕西 福建 江西 安徽 云南 贵州 辽宁 吉林 甘肃 青海 海南 宁夏 新疆 西藏 内蒙 海外 国内 国外 本地 当地 总部 分店 新店 老店 主动 被动 推荐 介绍 得意 满足 担心 放心 耐心 细心 用心 关心 爱心 信任 信心 责任 负责 对接 回访 续约 签约 签字 上报 上市 开业 试营 营业 营销 客流 人次 票房 门票 外卖 自提 到店 到账 转正 实习 答辩 面试 录用 离职 入职 绩效 工资 奖金 补贴 福利 社保 考勤 请假 迟到 早退 交接 换班 值班 排班 早班 晚班 夜班 高峰 淡季 旺季 季度 月份 年度 复盘 盘点 清点 清单 名单 菜单 单子 加单 大单 小单 下单 退税 坏账 涨价 降价 涨薪 降低 上涨 下降 增长 净增 食材 原料 水电 房租 人工 结余 宣传 广告 粉丝 会场 场地 酒店 车站 机场 地铁 公交 停车 公园 广场 商场 超市 食堂 餐厅 菜场 小区 街道 社工 义工 志愿 老年 青年 少年 儿童 幼儿 妇女 居民 村民 农民 粮食 蔬菜 前天 后天 上次 下次 这次 那次 上周 下周 本周 上月 下月 本月 上门 出门 开门 敲门 进去 回去 送到 赶到 认得 懂得 值得 难得 告诉 联系 回复 直接 别的 有的 大人 便条 冰箱 电工 微信 短信 邮件 退款 工单 优惠 免费 收费 账单 支出 销量 进度 数量 练习 课堂 教室 治疗 更新 升级 版本 网站 页面 界面 店员 白天 夜里 半夜 凌晨 傍晚 平均 总共 合计 其他 另外 喜欢 安心 踏实 方便 变化 超过 不到 差不多 越来越'''.split())      # common two-character words: a line never breaks inside one while there is another way
SMALL = set('a an the to of for and or in on at by with from as is are be our your their its this that no not we it into than'.split())
def seam(a, b, zh):
    """How bad it is to break a line between a and b: after punctuation is free, inside a word or between a number and its unit is worst."""
    x, y = a.rstrip()[-1], b.lstrip()[:1]
    if x in PUNCT: return 0
    if not zh: return .2 if re.split(r'\s', a.rstrip())[-1].lower() in SMALL else .02
    if x+y in WORDS: return .9
    if y in NOTBEFORE or x in NOTAFTER or x.isdigit() or y.isdigit(): return .6
    return .1 if y in BEFORE else .16 if x in '的了' else .3
def _even(tk, f, size, w, ls, k, title=False, cost=False):
    """Same number of lines, but breaking where the words allow it and never leaving a tiny last line."""
    aim = sum(width(t, f, size, ls) for t in tk)/k
    n = len(tk); zh = any(HAN.search(t) for t in tk); best = {(0, 0): (0, None)}
    for ln in range(1, k+1):
        for i in range(n):
            if (i, ln-1) not in best: continue
            s = ''
            for j in range(i, n):
                s += tk[j] if s or tk[j] != ' ' else ''
                t = s.rstrip(); lw = width(t, f, size, ls)
                if lw > w: break
                if not t or (ln == k) != (j == n-1): continue
                tiny = (0 if n < 4 or not _short(t) else 8 if zh or len(t) < 5 or n > 9 else .3) if ln == k else 0
                c = best[i, ln-1][0]+tiny+(((lw-aim)/aim)**2*(.22 if zh else .6) if title else 2*max(0, .42-lw/w) if ln == k == 2 and not zh else 0 if ln == k else ((w-lw)/w)**2)+(0 if ln == k else seam(t, ''.join(tk[j+1:j+3]), zh)*(.5 if title and not zh else 1))
                if (j+1, ln) not in best or c < best[j+1, ln][0]: best[j+1, ln] = (c, i, t)
    if (n, k) not in best: return None
    out, j = [], n
    for ln in range(k, 0, -1): _, i, t = best[j, ln]; out.append(t); j = i
    return (best[n, k][0], out[::-1]) if cost else out[::-1]
def slack(line, size): return .5*size if line[-1:] in tuple('，。、；：！？') else 0      # the empty half of a closing mark may pass the margin

SEEN = {}      # lines a field may take, for the field list
class Ctx:
    def __init__(s, lang, n, layout, base): s.L, s.n, s.layout, s.base = lang, n, layout, base; s.zh = lang == 'zh'; s.films = []; s.still = False; s.tone = 'light'; s.notes = []
    def stop(s, msg): raise Stop(f'page {s.n} ({s.layout}): {msg}')
    def z(s, zh, en): return zh if s.zh else en
    def u(s, unit): return '\u00a0'+unit if not s.zh and len(unit) > 1 and unit[0].isalpha() else unit      # 268 visits, but 4.6h and 74%
    def f(s, wt): return s.L+str(wt)
    def fit(s, field, text, w, big, small, lines=1, wt=700, h=None, lh=1.3, ls=0, title=False):
        """Largest size between big and small whose lines fit w (and h); stops with a length hint when even small is too big."""
        SEEN.setdefault((s.layout, re.sub(r'\[.*?\]', '', field)), set()).add(lines); text = str(text).strip(); font = s.f(wt); pick = None; pay = 1.1 if title or big >= 34 or lines == 1 else 2.4; ps = [q.strip() for q in text.split('\n')]
        for z in range(int(big), int(small)-1, -1 if big <= 60 else -2):
            if len(ps) > lines: break                                  # the author's own line breaks come first
            if all(width(q, font, z, ls) <= w+(slack(q, z) if title else 0) for q in ps) and (h is None or len(ps)*z*lh <= h+1):
                tot = pay*(big-z)/big+.05*len(ps)
                if pick is None or tot < pick[0]: pick = (tot, z, ps)
                break
            if len(ps) == 1 and lines == 1 or sum(width(q, font, z, ls) for q in ps) > lines*(w+.5*z): continue      # cannot fit whatever the breaks
            tot, out = pay*(big-z)/big, []
            for q in ps:
                tk = tokens(q); g = _lines(tk, font, z, w, ls); r = g and ((0, g) if len(g) == 1 else _even(tk, font, z, w, ls, len(g), title, True))
                if not r: out = None; break
                tot += r[0]*(1 if title or big >= 34 else .5)+.05*len(r[1]); out += r[1]
            if out and len(out) <= lines and (h is None or len(out)*z*lh <= h+1) and (pick is None or tot < pick[0]-1e-9): pick = (tot, z, out)
        if pick: return pick[1], pick[2]
        if len(ps) > lines: s.stop(f'"{field}" has {len(ps)} lines; this place takes {lines}. Remove the \\n line breaks.')
        n = len(text.replace('\n', '')); lo, hi = 0, len(text)-1        # tries it: the longest beginning of this very text that fits
        while lo < hi:
            k = (lo+hi+1)//2; ln = [x for q in text[:k].split('\n') for x in (_lines(tokens(q), font, small, w, ls) or [q]*99)]
            if ln and len(ln) <= lines and (h is None or len(ln)*small*lh <= h+1): lo = k
            else: hi = k-1
        s.stop(f'"{field}" is too long ({n} characters); about {max(1, len(text[:lo].replace(chr(10), "").strip()))} fit here. Shorten it, move the detail elsewhere, or split the page.')
    def one(s, field, text, w, big, small, lines=1, wt=700, **k):
        """→ (inner HTML, style): the style is empty while the text fits at the size of the style sheet."""
        z, ln = s.fit(field, text, w, big, small, lines, wt, **k); return J(ln), '' if z == int(big) else f'font-size:{z}px'
    def group(s, field, texts, w, big, small, lines=1, wt=700, h=None, **k):
        """Items of one row share one size. w and h may be lists. field contains {} for the number of the item, or is a list of names."""
        name = (lambda i: field[i]) if isinstance(field, list) else lambda i: field.format(i+1)
        ws = w if isinstance(w, (list, tuple)) else [w]*len(texts); hs = h if isinstance(h, (list, tuple)) else [h]*len(texts); got = [(i, t) for i, t in enumerate(texts) if t]
        z = min([s.fit(name(i), t, ws[i], big, small, lines, wt, h=hs[i], **k)[0] for i, t in got] or [int(big)])
        out = ['']*len(texts)
        while True:                                       # the breaks are chosen again at the common size; if one of them asks for a smaller one, all follow
            r = [s.fit(name(i), t, ws[i], z, min(z, small), lines, wt, h=hs[i], **k) for i, t in got]; z1 = min([q[0] for q in r] or [z])
            if z1 == z: break
            z = z1
        for (i, t), q in zip(got, r): out[i] = J(q[1])
        return out, '' if z == int(big) else f'font-size:{z}px'
    def big(s, field, num, unit, w, big, small, ratio=.5, gap=.06, ls=-.02):
        """A large figure with a smaller unit after it → (inner HTML, style)."""
        f = s.f(700)
        for z in range(int(big), int(small)-1, -2):
            if width(num, f, z, ls)+(width(unit, f, z*ratio, ls)+gap*z*ratio if unit else 0) <= w: return X(num)+(f'<span>{X(unit)}</span>' if unit else ''), '' if z == int(big) else f'font-size:{z}px'
        s.stop(f'"{field}" is too long: "{num}{unit}" does not fit even at {small}px. Use a larger unit (万, 亿, k, M) or fewer decimals')
    def img(s, name): return f'data:image/webp;base64,@@zx:b64:source/media/{name}.webp@@'
    def scene(s, d, key, alt, box):
        """The main picture of a page: the theme's own film, or "art" (a drawing on a plain background, cut out) or "image" (photo or screenshot, shown whole in a frame) in box."""
        if d.get('art') and d.get('image'): s.stop('write "art" or "image", not both')
        x, y, w, h = box
        if d.get('art') or d.get('image'):
            if d.get('image') and 180 < y < 300 and h > 300: y += 30; h -= 30              # a framed picture needs more air under the title
            s.still = True; k = 'art' if d.get('art') else 'image'; src, iw, ih = s.picture(k, d[k]); r = min(w/iw, h/ih); a, b = iw*r, ih*r
            return f'<div class="st-pic {"own" if k == "art" else "shot"}" style="left:{x+(w-a)/2:.0f}px;top:{y+(h-b)/2:.0f}px;width:{a:.0f}px;height:{b:.0f}px"><img src="{src}" alt="{html.escape(plain(d["title"]))}" draggable="false"></div>'
        s.films.append(key); l, t, a, b = RECT[key]
        return f'<div class="st-pic" style="left:{l}px;top:{t}px;width:{a}px;height:{b}px"><img src="{s.img("still_"+key)}" alt="{html.escape(alt)}" draggable="false"></div>'
    def picture(s, field, p):
        """A picture file of this deck → (data URL, width, height). field "art…": the plain background is removed."""
        q = os.path.join(s.base, p)
        if not os.path.isfile(q): s.stop(f'"{field}" picture not found: {p} (paths are relative to pages.json)')
        kind = {'jpg': 'jpeg', 'jpeg': 'jpeg', 'png': 'png', 'webp': 'webp'}.get(p.rsplit('.', 1)[-1].lower())
        if not kind: s.stop(f'"{field}" picture must be png, jpg or webp: {p}')
        if field.split('.')[-1] == 'art':
            try: q, w, h, rim = cutout.cut(q, s.tone); kind = 'png'
            except cutout.Bad as e: s.stop(f'"{field}" picture {p} {e}.')
            if rim: s.notes.append(f'page {s.n} ({s.layout}): "{field}" picture {p} '+('has a shadow painted on its white floor' if rim == 'white' else 'has a black background')+f', which leaves a {rim} rim on this {dict(light="light", dark="black", red="red")[s.tone]} page. '+{'light': 'Draw it again on pure white (#FFFFFF)', 'dark': 'Draw it again on pure black (#000000)', 'red': 'Leave "art" out here'}[s.tone]+', or save it with a transparent background.')
        else:
            try: w, h = size_of(open(q, 'rb').read())
            except (ValueError, struct.error, IndexError): s.stop(f'"{field}" picture {p} cannot be read; save it again as an ordinary png or jpg')
        return f'data:image/{kind};base64,'+base64.b64encode(open(q, 'rb').read()).decode(), w, h
    @staticmethod
    def near(x, pool): m = difflib.get_close_matches(str(x), list(pool), 1, .5); return f' (did you mean "{m[0]}"?)' if m else ''

def size_of(b):
    """Width and height of a png, jpg or webp file."""
    if b[:8] == b'\x89PNG\r\n\x1a\n': return struct.unpack('>II', b[16:24])
    if b[:4] == b'RIFF' and b[8:12] == b'WEBP':
        k = b[12:16]
        if k == b'VP8X': return 1+int.from_bytes(b[24:27], 'little'), 1+int.from_bytes(b[27:30], 'little')
        if k == b'VP8L': v = int.from_bytes(b[21:25], 'little'); return 1+(v & 0x3fff), 1+(v >> 14 & 0x3fff)
        return struct.unpack('<H', b[26:28])[0] & 0x3fff, struct.unpack('<H', b[28:30])[0] & 0x3fff
    if b[:2] == b'\xff\xd8':
        i = 2; turn = False
        while i < len(b):
            m = b[i+1]; n = struct.unpack('>H', b[i+2:i+4])[0]
            if m == 0xe1 and b[i+4:i+8] == b'Exif':                      # phone photos: the turn is only noted, browsers apply it
                t = b[i+10:i+2+n]; o = '<' if t[:2] == b'II' else '>'; at = struct.unpack(o+'I', t[4:8])[0]
                for j in range(struct.unpack(o+'H', t[at:at+2])[0]):
                    g = t[at+2+j*12:at+14+j*12]
                    if struct.unpack(o+'H', g[:2])[0] == 0x112: turn = struct.unpack(o+'H', g[8:10])[0] > 4
            if 0xc0 <= m <= 0xcf and m not in (0xc4, 0xc8, 0xcc): h, w = struct.unpack('>HH', b[i+5:i+9]); return (h, w) if turn else (w, h)
            i += 2+n
    raise ValueError

RECT = json.load(open(f'{HERE}/steel_rects.json'))      # where the film of each picture sits on the page: left, top, width, height
def X(t): return html.escape(str(t), quote=False)
def J(ln): return '<br>'.join(X(x) for x in ln)
def plain(t): return re.sub(r'\s*\n\s*', ' ' if not HAN.search(t) else '', t)
def st(*parts): p = ';'.join(x for x in parts if x); return f' style="{p}"' if p else ''
def el(tag, cls, inner, *style, more=''): return f'<{tag}'+(f' class="{cls}"' if cls else '')+more+st(*style)+f'{E}>{inner}</{tag}>'
def decimals(vals): return min(2, max([len(str(v).split('.')[1].rstrip('0')) or 1 if isinstance(v, float) and '.' in str(v) else 0 for v in vals] or [0]))
def fmt(v, dec=0, plus=False):
    """1280 → 1,280; a real minus sign; plus=True always shows the sign."""
    t = f'{abs(v):,.{dec}f}'; return ('−' if v < 0 else '+' if plus else '')+t
def r2(v): return f'{v:.4f}'.rstrip('0').rstrip('.')

def head(c, d):
    """The title of an inner page: one line at full size; longer ones get smaller, very long ones take two smaller lines."""
    big, ls = c.z(104, 92), c.z(0, -.015); t = d['title'].strip()
    if '\n' not in t:
        for z in range(big, c.z(74, 66)-1, -2):
            if width(t, c.f(700), z, ls) <= 1716+slack(t, z): return el('h2', 'st-title', X(t), '' if z == big else f'font-size:{z}px')
    z, ln = c.fit('title', t, 1712, c.z(60, 58), c.z(50, 46), 2, ls=ls, lh=1.1, title=True)
    return el('h2', 'st-title', ''.join(f'<span>{X(q)}</span>' for q in ln), f'top:{c.z(76, 78)}px;font-size:{z}px;line-height:1.12')
def tall(c, d, room, big, small, lh, lines=3):
    """The title of a full-picture page. room(y0, y1) = how wide a line between these heights may be, measured from the first line's top."""
    t, f, ls, best = d['title'].strip(), c.f(700), c.z(0, -.015), None; ps = [q.strip() for q in t.split('\n')]
    ok = lambda ln, z: all(width(q, f, z, ls) <= room(i*z*lh, (i+1)*z*lh)+slack(q, z) for i, q in enumerate(ln))
    for z in range(big, small-1, -2):
        for k in range(len(ps), lines+1):
            w = max(room(i*z*lh, (i+1)*z*lh) for i in range(k))+z*.5
            if k == len(ps): q = (0, ps)
            elif len(ps) == 1: q = _even(tokens(t), f, z, w, ls, k, True, True)
            else: continue
            if q and ok(q[1], z):
                cost = q[0]+1.1*(big-z)/big+.05*k
                if best is None or cost < best[0]-1e-9: best = (cost, z, q[1])
    if not best: c.stop(f'"title" is too long for this page ({len(plain(t))} characters); keep it to about {c.z(16, 40)}, or use a page with a one-line title')
    return best[1], best[2]
def spans(ln): return ''.join(f'<span>{X(q)}</span>' for q in ln)

LAYOUTS = {}
def layout(name, use, fields, tone='light', film='', example=None):
    """fields: 'text' required, 'text?' optional; see steel_make.check for all kinds."""
    def deco(fn): LAYOUTS[name] = dict(fn=fn, use=use, fields=fields, tone=tone, film=film); return fn
    return deco
PIC = dict(art='art?', image='image?')      # pages whose main picture can be replaced
