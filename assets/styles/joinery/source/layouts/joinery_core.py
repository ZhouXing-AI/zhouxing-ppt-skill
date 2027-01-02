# -*- coding: utf-8 -*-
"""Joinery · 红蓝木作 page engine. Python 3 standard library only.

An agent writes pages.json (layout name + content). This file measures the text, picks sizes and line breaks and checks the
numbers; the layouts in joinery_pages_*.py turn each page into a slide. The wooden pictures themselves are drawn in the browser
from the same numbers, so a chart can never disagree with its figures. When something cannot fit or a field is wrong it stops
and says which page, which field and what to do. Never edit the generated HTML by hand.
"""
import base64, difflib, html, json, os, re, joinery_cutout as cutout
HERE = os.path.dirname(os.path.abspath(__file__)); MET = json.load(open(f'{HERE}/joinery_metrics.json', encoding='utf-8'))
class Stop(Exception): pass

# ------------------------------------------------------------------ text: measuring, breaking, fitting
HAN = re.compile(r'[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]')
CLOSE, OPEN = '，。、；：！？）》」』】”’…—,.;:!?)]}%', '（《「『【“‘([{'
def adv(ch, f): w = MET[f].get(ch); return w if w is not None else 1.0 if HAN.match(ch) else .6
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
def seam(a, b, zh):
    """How bad it is to break a line between a and b: after punctuation is free, inside a word or between a number and its unit is worst."""
    x, y = a.rstrip()[-1], b.lstrip()[:1]
    if x in PUNCT: return 0
    if not zh: return .02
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
                c = best[i, ln-1][0]+tiny+(((lw-aim)/aim)**2*.22 if title else 0 if ln == k else ((w-lw)/w)**2)+(0 if ln == k else seam(t, ''.join(tk[j+1:j+3]), zh))
                if (j+1, ln) not in best or c < best[j+1, ln][0]: best[j+1, ln] = (c, i, t)
    if (n, k) not in best: return None
    out, j = [], n
    for ln in range(k, 0, -1): _, i, t = best[j, ln]; out.append(t); j = i
    return (best[n, k][0], out[::-1]) if cost else out[::-1]
def wrap(s, f, size, w, ls=0, title=False):
    """Lines that fit in w. '\\n' forces a break. A last line never holds one lone word or one or two characters."""
    res = []
    for part in str(s).split('\n'):
        tk = tokens(part); ln = _lines(tk, f, size, w, ls)
        if ln is None: return None
        if not title and 1 < len(ln) < 7: res += _even(tk, f, size, w, ls, len(ln)) or ln; continue
        if len(ln) > 1 and title:                                  # titles: lines of about the same length
            lo, hi = w*.45, w
            for _ in range(9):
                mid = (lo+hi)/2; q = _lines(tk, f, size, mid, ls)
                if q and len(q) == len(ln): ln, hi = q, mid
                else: lo = mid
        k = .98
        while len(ln) > 1 and _short(ln[-1]) and k > .5:           # pull one more word down, no more than needed
            q = _lines(tk, f, size, w*k, ls); k -= .02
            if q and len(q) == len(ln): ln = q if not _short(q[-1]) else ln
            elif q: break
        res += ln
    return res


# ------------------------------------------------------------------ one page: fields, facts, titles
class F:
    """One field: kind is text, num, nums, texts, list, one or art; lo–hi is the range of a number or the number of entries."""
    def __init__(s, kind, doc, lo=None, hi=None, of=None, opt=False): s.kind, s.doc, s.lo, s.hi, s.of, s.opt = kind, doc, lo, hi, of, opt
def opt(f): return F(f.kind, f.doc, f.lo, f.hi, f.of, True)
LAYOUTS = {}
def layout(id_, use_, cls_=None, **spec):
    def deco(fn): LAYOUTS[id_] = dict(fn=fn, use=use_, fields=spec, cls=cls_); return fn
    return deco
def E(s): return html.escape(str(s))
ED = ' data-edit="true"'
def raw(v):
    v = round(float(v), 4); return str(int(v)) if v == int(v) else f'{v:g}' if abs(v) < 1e6 else str(v)
def num(v):
    """A number the way it is printed: 2,400."""
    t = raw(v); a, _, b = t.partition('.'); m = a.lstrip('-'); return a[:len(a)-len(m)]+(f'{int(m):,}' if m.isdigit() else m)+(_+b)
def sign(v): return ('+' if v > 0 else '−' if v < 0 else '')+num(abs(v))
def r1(v): return int(v*10+.5+1e-9)/10 if v >= 0 else -int(-v*10+.5+1e-9)/10
def r0(v): return int(v+.5+1e-9) if v >= 0 else -int(-v+.5+1e-9)
def clamp(a, v, b): return max(a, min(b, v))
GIF = 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='      # stands in until the browser has drawn the wood
EN1 = {'spinning-top': 74, 'racetrack': 74, 'layers': 74}

class Ctx:
    def __init__(s, lang, n, layout, base): s.L, s.n, s.layout, s.base = lang, n, layout, base; s.zh = lang == 'zh'; s.facts = {}; s.notes = []; s.ls = -.01 if s.zh else -.015
    def stop(s, msg): raise Stop(f'page {s.n} ({s.layout}): {msg}')
    def z(s, zh, en): return zh if s.zh else en
    @staticmethod
    def near(k, names): m = difflib.get_close_matches(str(k), list(names), 1, .5); return f' (did you mean "{m[0]}"?)' if m else ''
    # ---- fitting
    def room(s, field, text, font, size, w, small=None, ls=0, why=''):
        """One line: the largest size from size down to small that fits in w, or a message with the length that fits."""
        text = str(text); small = small or size; u = width(text, font, 1, ls)
        if u*size <= w: return size
        z = int(w/u*2)/2 if u else size
        if z >= small: return z
        lo = 0
        while lo < len(text) and width(text[:lo+1], font, small, ls) <= w: lo += 1
        s.stop(f'"{field}" is too long ("{text}", {len(text)} characters); about {max(1, lo)} fit here{why}. Shorten it.')
    def para(s, field, text, font, size, w, lines, small=None, ls=0, why=''):
        """Up to `lines` lines at one size; \\n forces a break. Returns (size, [lines])."""
        text = str(text).strip(); z = size
        while z >= (small or size):
            ln = wrap(text, font, z, w, ls)
            if ln and len(ln) <= lines: return z, ln
            z -= 1
        if text.count('\n') >= lines: s.stop(f'"{field}" has {text.count(chr(10))+1} lines; this place takes {lines}. Remove \\n line breaks.')
        lo, hi = 0, len(text)-1
        while lo < hi:
            k = (lo+hi+1)//2; ln = wrap(text[:k].strip(), font, small or size, w, ls) if text[:k].strip() else ['']
            if ln and len(ln) <= lines: lo = k
            else: hi = k-1
        s.stop(f'"{field}" is too long ({len(text)} characters); about {max(1, lo)} fit here{why}. Shorten it or move the detail elsewhere.')
    def big(s, field, text, w, top, small, lines, h, lh):
        """A display title: size and line breaks are chosen together; \\n keeps the author's breaks. w may be a function of the line number."""
        text = str(text).strip(); W = w if callable(w) else lambda i: w; ls = s.ls; best = None; ps = [q.strip() for q in text.split('\n')]
        if len(ps) > lines: s.stop(f'"{field}" has {len(ps)} lines; this place takes {lines}. Remove \\n line breaks.')
        for z in range(int(top), int(small)-1, -1):
            if len(ps) > 1:
                if len(ps)*z*lh <= h+1 and all(width(q, 'serif6', z, ls) <= W(i) for i, q in enumerate(ps)): return z, ps
                continue
            tk = tokens(text); m = min(W(i) for i in range(lines)); g = _lines(tk, 'serif6', z, m, ls)
            if width(text, 'serif6', z, ls) <= W(0) and z*lh <= h+1: q = (0, [text]); k = 1
            elif not g: continue
            else:
                q = None
                for k in range(max(2, len(g)), lines+1):
                    if k*z*lh > h+1: break
                    q = _even(tk, 'serif6', z, m, ls, k, True, True)
                    if q: break
                if not q: continue
            cost = q[0]+1.1*(top-z)/top+.05*k
            if best is None or cost < best[0]-1e-9: best = (cost, z, q[1])
        if best: return best[1], best[2]
        n = len(text.replace('\n', '')); lo = 0
        for i in range(min(lines, max(1, int((h+1)/(small*lh))))):
            u = width('字' if s.zh else 'e', 'serif6', small, ls); lo += int(W(i)/u)
        s.stop(f'"{field}" is too long ({n} characters'+(f' in {len(ps)} lines' if len(ps) > 1 else '')+f'); about {max(1, int(lo*(.92 if s.zh else .86)))} fit here in all'+(', and no single line may be longer than its share' if len(ps) > 1 else '')+'. Shorten it.')
    # ---- facts: numbers worked out from the data; texts may use them as {name}
    def fill(s, field, text):
        def one(m):
            k = m[1].strip()
            if k not in s.facts: s.stop(f'"{field}" uses {{{k}}}, which this page does not have'+s.near(k, s.facts)+(f'. Available: {", ".join("{%s}" % x for x in s.facts)}' if s.facts else ''))
            return str(s.facts[k])
        return re.sub(r'\{([^{}]{1,30})\}', one, str(text))
    # ---- title and lead
    def head(s, p, tag='h1', right=0, right2=0, limit=1696, low=0):
        """Pages with a one-line title. right / right2: what the figure in the upper right takes from the title and from the lead; low: room for the lead when it is less."""
        base = s.z(92, EN1.get(s.layout, 80)); parts = [q.strip() for q in p['title'].split('\n') if q.strip()]; t = ('' if s.zh else ' ').join(parts); w = min(limit, 1696-(right+60 if right else 0))
        size = s.room('title', t, 'serif6', base, w, s.z(62, 54), s.ls, ' on one line'+(' beside the figure in the upper right' if right or limit < 1696 else ''))
        sty = f' style="font-size:{size:g}px;top:{84+(92-size)*.5:.0f}px"' if size < base else ''
        o = f'<{tag} class="as-title"{ED}{sty}>'+''.join(f'<span>{E(q)}</span>' for q in (parts if s.zh else [t]))+f'</{tag}>'
        if p.get('sub'):
            q = s.fill('sub', p['sub']).replace('\n', '' if s.zh else ' '); w2 = min(low or limit, 1696-(right2+60 if right2 else 0)); z = s.room('sub', q, 'sans4', 30, w2, 28, .02 if s.zh else .002, ' on one line'+(' beside the note in the upper right' if right2 else ''))
            o += f'\n <p class="as-lead"{ED}'+(f' style="font-size:{z:g}px"' if z < 30 else '')+f'>{E(q)}</p>'
        return o
    def head2(s, p, base, w, w2, tag='h1', low=False):
        """Pages with a two-line title at the left. w: room for each title line, w2: room for the lead; low: the lead sits at the bottom."""
        size, ln = s.big('title', p['title'], w, base, min(base, s.z(62, 54)), 2, 2.6*base, 1.24); sty = f' style="font-size:{size:g}px"' if size < base else ''
        o = f'<{tag} class="as-title"{ED}{sty}>'+''.join(f'<span>{E(q)}</span>' for q in ln)+f'</{tag}>'
        if p.get('sub'):
            z, l2 = s.para('sub', s.fill('sub', p['sub']), 'sans4', 30, w2, 1 if low else 2, 28, .02 if s.zh else .002); y = 84+len(ln)*size*1.24+22; st = '' if low else f'top:{y:.0f}px' if len(ln) == 1 or (size < base and size < 80) else ''; st += ';font-size:%dpx' % z if z < 30 else ''; st = st.strip(';')
            o += f'\n <p class="as-lead"{ED}'+(f' style="{st}"' if st else '')+'>'+'<br>'.join(map(E, l2))+'</p>'
        return o
    def corner(s, cls, value, unit, text, size=136, half=True, usize=None):
        """The red figure in the upper right with its note. Returns (html, width of the figure, width of the note)."""
        text = s.fill('callout', text); a = width(value, 'serif6', size, -.045)+((width(unit, 'serif6', size*.5)+size*.04) if half and unit else width(unit, 'sans6', usize or size*.3)+size*.12 if unit else 0)
        if a > 860: s.stop(f'the figure {value}{unit} is too wide; use a shorter unit or larger steps (for example 1.2 with the unit "万" instead of 12000)')
        z = s.room('callout', text, 'sans4', 28, 760); return f'<div class="{cls}"><strong{ED}>{E(value)}'+(f'<span>{E(unit)}</span>' if unit else '')+f'</strong><p{ED}>{E(text)}</p></div>', a, width(text, 'sans4', 28)
    def pic(s, alt): return f'<img class="as-pic" src="{GIF}" data-key="" alt="{E(alt)}" draggable="false">'
    def hot(s, field, p, items, default):
        """Index of the entry painted red: the one named in the field, or the default."""
        v = p.get(field)
        if not v: return default
        names = [q['name'] for q in items]
        if v not in names: s.stop(f'"{field}" is "{v}"'+s.near(v, names)+f'; it must be one of: {", ".join(names)}')
        return names.index(v)
    def art(s, field, path):
        """A picture of the user's own: a WebP, PNG, JPEG or SVG file, path relative to source/."""
        f = os.path.normpath(os.path.join(s.base, path)); x = os.path.splitext(f)[1].lower().lstrip('.'); mime = {'png': 'png', 'jpg': 'jpeg', 'jpeg': 'jpeg', 'webp': 'webp', 'svg': 'svg+xml'}.get(x)
        if not mime: s.stop(f'"{field}" is "{path}"; use a PNG, WebP, JPEG or SVG file')
        if not os.path.isfile(f): s.stop(f'"{field}": there is no file {f}. Put the picture in source/media/ and write "media/name.png"')
        if os.path.getsize(f) > 12e6: s.stop(f'"{field}": {path} is larger than 12 MB; save it as WebP or make it smaller')
        w = h = 0; shade = False
        if mime != 'svg+xml':                                   # a plain background is taken away, a transparent one is kept
            try: f, w, h, shade = cutout.cut(f); mime = 'png'
            except cutout.Bad as e: s.stop(f'"{field}": the picture {path} {e}')
        return f'data:image/{mime};base64,'+base64.b64encode(open(f, 'rb').read()).decode(), w, h, shade
    def photo(s, field, path):
        """A picture shown as it is, with its background: WebP, PNG, JPEG or SVG. Returns (source, width, height)."""
        f = os.path.normpath(os.path.join(s.base, path)); x = os.path.splitext(f)[1].lower().lstrip('.'); mime = {'png': 'png', 'jpg': 'jpeg', 'jpeg': 'jpeg', 'webp': 'webp', 'svg': 'svg+xml'}.get(x)
        if not mime: s.stop(f'"{field}" is "{path}"; use a PNG, WebP, JPEG or SVG file')
        if not os.path.isfile(f): s.stop(f'"{field}": there is no file {f}. Put the picture in source/media/ and write "media/name.png"')
        if os.path.getsize(f) > 12e6: s.stop(f'"{field}": {path} is larger than 12 MB; save it as WebP or make it smaller')
        b = open(f, 'rb').read(); w, h = cutout.size(b) if mime != 'svg+xml' else (0, 0); return f'data:image/{mime};base64,'+base64.b64encode(b).decode(), w, h
def joint(items, zh): return ('；' if zh else '; ').join(items)

# ------------------------------------------------------------------ layouts 30–99: the slide is a title, a line under it and one wooden scene
# Sizes and positions inside these scenes are worked out in the browser; how long each text may be is measured beforehand (joinery_limits.json).
TL, SB, NM, TX = F('text', '标题，写 \\n 断成两行'), F('text', '标题下面的说明', opt=True), F('text', '名称'), F('text', '一句说明', opt=True)
def br(s): return '<br>'.join(E(q.strip()) for q in str(s).split('\n'))
def el(tag, s, attrs=''): return '' if s is None or s == '' else '<%s%s%s>%s</%s>' % (tag, attrs, ED, br(s), tag)
def big2(v, unit): return '<h2%s>%s%s</h2>' % (ED, E(v), '<i>%s</i>' % E(unit) if unit else '')
def rows(I, cls, f, attrs=None): return ''.join('<div class="%s"%s>%s</div>' % (cls, attrs(q, i) if attrs else '', f(q, i)) for i, q in enumerate(I))
def NT(q, i): return el('h3', q.get('name'))+el('p', q.get('text'))
def V(q, i): return ' style="--v:%s"' % raw(q['value'])
def HOT(k): return lambda q, i: ' data-hot' if i == k else ''
def CHART(n): return f'<div class="as-chart{n}"></div>'
def r4(v): return round(float(v), 4)
def figure(s):
    """The number inside a text such as ¥1,280 or 64%, or None."""
    m = re.search(r'[+\-−–]?\d[\d,]*(?:\.\d+)?', str(s)); return float(re.sub('[−–]', '-', m[0]).replace(',', '')) if m else None
def whole(c, n, v):
    if abs(v-round(v)) > 1e-9: c.stop(f'"{n}" is {num(v)}; write a whole number')
    return int(round(v))
def totals(c, I):
    b = max(I, key=lambda q: q['value']); c.facts.update(total=num(r4(sum(q['value'] for q in I))), max=num(b['value']), max_name=b['name'])
def alt2(c, I, zh, en, u=''): t = [f'{q["name"]} {num(q["value"])}{u}' for q in I]; return zh+'：'+joint(t, True), en+': '+joint(t, False)
def same_length(c, I, field, n, head):
    for i, q in enumerate(I):
        if len(q[field]) != n: c.stop(f'"items[{i+1}].{field}" has {len(q[field])} entries, but "{head}" has {n}')
def photo(c, field, path, alt='', extra=''):
    src, w, h = c.photo(field, path); return '<div class="as-photo"%s><img src="%s" alt="%s" draggable="false">%s</div>' % (f' style="--ar:{w/h:.4f}"' if w and h else '', src, E(alt or ''), extra)
def own(c, field, path, alt):
    """A cut-out picture of the user's own that stands in the scene instead of the theme's wooden object."""
    src, w, h, shade = c.art(field, path); return f'<img class="as-own" src="{src}" data-w="{w}" data-h="{h}"{" data-shade" if shade else ""} alt="{E(alt)}" draggable="false">'
def scene(c, p, cls, alt, inner, style='', attrs='', title=E):
    k = re.match(r'<div class="as-chart\d+"></div>', inner); chart = k[0] if k else ''; inner = inner[len(chart):]; t = [q.strip() for q in p['title'].split('\n') if q.strip()]
    o = f'<h1 class="as-title"{ED}>'+''.join(f'<span>{title(q)}</span>' for q in t)+'</h1>'
    if p.get('sub'): o += '\n '+el('p', c.fill('sub', p['sub']), ' class="as-lead"')
    return o+f'\n <div class="as-stage79 {cls}"'+(f' style="{style}"' if style else '')+attrs+'>'+chart+c.pic(alt[0] if c.zh else alt[1])+inner+'</div>'
