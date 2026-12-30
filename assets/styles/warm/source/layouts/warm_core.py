# -*- coding: utf-8 -*-
#!/usr/bin/env python3
"""Warm · 暖调水彩 page engine. Python 3 standard library only.

An agent writes pages.json (layout name + content). This file measures the text, picks sizes and line breaks,
arranges however many items there are, and returns finished slide sections. When something cannot fit or a field is
wrong it stops and says which page, which field and what to do. Never edit the generated HTML by hand.
"""
import base64, warm_cutout as cutout,  datetime,  difflib,  html,  json,  math,  os,  random,  re
HERE = os.path.dirname(os.path.abspath(__file__)); MET = json.load(open(f'{HERE}/warm_metrics.json', encoding='utf-8'))
INK, SUB, BODY, ROSE, SAGE, HONEY = '#4d382c', '#7b624e', '#79614c', '#a66e51', '#5d7051', '#94783c'
FF = dict(cjk='WarmCJK,serif', hand='WarmHand,cursive', sans='WarmSans,sans-serif', type='WarmType,monospace')
class Stop(Exception): pass

# ------------------------------------------------------------------ text: measuring, breaking, fitting
HAN = re.compile(r'[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]')
CLOSE, OPEN = '，。、；：！？）》」』】”’…—,.;:!?)]}%', '（《「『【“‘([{'
def adv(ch, f): w = MET[f]['w'].get(ch); return w if w is not None else 1.0 if HAN.match(ch) else MET['cjk']['w'].get(ch, .6)
def width(s, f, size, ls=0): return sum(adv(c, f)+ls for c in s)*size*(1.03 if f == 'hand' else 1.005)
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

OWN = {}
def canvas(a):
    """Where the paint sits on a picture of its own: [width/height, left, top, right, bottom], laid out like the theme's pictures."""
    if a not in OWN: return [1.5, .05, .05, .95, .95]
    r = OWN[a][1]/OWN[a][2]; bh = min(.77, .76*1.5/r); bw = bh*r/1.5; return [1.5, .5-bw/2, .88-bh, .5+bw/2, .88]

class Ctx:
    def __init__(s, lang, n, layout, lib, base): s.L, s.n, s.layout, s.lib, s.base = lang, n, layout, lib, base; s.zh = lang == 'zh'; s.defs = {}; s.pre = f'wp{n}'; s.slots = 0
    def stop(s, msg): raise Stop(f'page {s.n} ({s.layout}): {msg}')
    T = property(lambda s: 'cjk' if s.zh else 'hand'); B = property(lambda s: 'cjk' if s.zh else 'sans')
    def z(s, zh, en): return zh if s.zh else en
    def fit(s, field, text, font, w, big, small, lines=1, h=None, lh=1.4, ls=0, title=False):
        """Largest size between big and small whose lines fit; stops with a length hint when even small is too big."""
        text = str(text).strip(); size = big
        if title and lines > 1 and '\n' not in text:                # size and line breaks are chosen together: a little smaller beats breaking inside a phrase
            tk = tokens(text); pick = None
            for z in range(int(big), int(small)-1, -2):
                g = _lines(tk, font, z, w, ls)
                if not g: continue
                for k in range(len(g), lines+1):
                    if h is not None and k*z*lh > h+1: continue
                    q = (0, g) if k == 1 else _even(tk, font, z, w, ls, k, True, True)
                    if q and (pick is None or q[0]+1.1*(big-z)/big+.05*k < pick[0]-1e-9): pick = (q[0]+1.1*(big-z)/big+.05*k, z, q[1])
            if pick: return pick[1], pick[2]
        if title and '\n' in text:                                   # the author chose the breaks: get smaller before breaking anywhere else
            ps = text.split('\n')
            for z in range(int(big), int(small)-1, -2):
                if len(ps) <= lines and all(width(q.strip(), font, z, ls) <= w for q in ps) and (h is None or len(ps)*z*lh <= h+1): return z, [q.strip() for q in ps]
            pick = None                                              # still too wide: keep those breaks and split the long part where the words allow it
            for z in range(int(big), int(small)-1, -2):
                tot, out = 1.1*(big-z)/big, []
                for q in ps:
                    tk = tokens(q.strip()); g = _lines(tk, font, z, w, ls); r = g and ((0, g) if len(g) == 1 else _even(tk, font, z, w, ls, len(g), True, True))
                    if not r: out = None; break
                    tot += r[0]; out += r[1]
                if out and len(out) <= lines and (h is None or len(out)*z*lh <= h+1) and (pick is None or tot < pick[0]-1e-9): pick = (tot, z, out)
            if pick: return pick[1], pick[2]
        while size >= small:
            ln = wrap(text, font, size, w, ls, title)
            if ln and len(ln) <= lines and (h is None or len(ln)*size*lh <= h+1): return size, ln
            size -= 1 if size <= 60 else 2 if size <= 140 else 8
        if text.count('\n') >= lines: s.stop(f'"{field}" has {text.count(chr(10))+1} lines; this place takes {lines}. Remove the \\n line breaks.')
        n = len(text.replace('\n', '')); lo, hi = 0, len(text)-1                      # tries it: the longest beginning of this very text that fits
        while lo < hi:
            k = (lo+hi+1)//2; ln = wrap(text[:k].strip(), font, small, w, ls, title) if text[:k].strip() else ['']
            if ln and len(ln) <= lines and (h is None or len(ln)*small*lh <= h+1): lo = k
            else: hi = k-1
        room = max(1, len(text[:lo].replace('\n', '').strip()))
        s.stop(f'"{field}" is too long ({n} characters); about {room} fit here. Shorten it, move the detail elsewhere, or split the page.')
    def art(s, name): p = f'{HERE}/../media/{name}.webp'; return 'data:image/webp;base64,'+base64.b64encode(open(p, 'rb').read()).decode()
    def tex(s, name):
        i = f'{s.pre}-{name}'; s.defs[i] = f'<pattern id="{i}" width="1" height="1" patternContentUnits="objectBoundingBox"><image href="{s.art("n-t-"+name)}" width="1" height="1" preserveAspectRatio="none"/></pattern>'; return f'url(#{i})'
    def wob(s, k=3): i = f'{s.pre}-wob{k}'; s.defs[i] = f'<filter id="{i}" filterUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><feTurbulence type="fractalNoise" baseFrequency=".016" numOctaves="2" seed="{s.n+k}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{k}"/></filter>'; return f'url(#{i})'
    def rough(s, g): return f'<g filter="{s.wob()}">{g}</g>'      # hand-cut edges: filter the whole group once
    def svg(s, inner, z=1, extra=''): d = ''.join(s.defs.values()); s.defs = {}; return f'<svg class="wx-full" style="z-index:{z}" viewBox="0 0 1920 1080" aria-hidden="true"{extra}><defs>{d}</defs>{inner}</svg>'
    def pic(s, field, it, box, name, cover=False):
        """A picture box. "art": one of the theme's 30 pictures. "image": the user's own photo or screenshot, cropped to fill."""
        x, y, w, h = box; st = f'position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px'
        if it.get('image'):
            p = it['image']
            if not p.startswith('data:'):
                q = os.path.join(s.base, p)
                if not os.path.isfile(q): s.stop(f'"{field}" image not found: {p} (paths are relative to pages.json)')
                kind = {'jpg': 'jpeg', 'jpeg': 'jpeg', 'png': 'png', 'webp': 'webp', 'svg': 'svg+xml'}.get(p.rsplit('.', 1)[-1].lower())
                if not kind: s.stop(f'"{field}" image must be jpg, png, webp or svg: {p}')
                p = f'data:image/{kind};base64,'+base64.b64encode(open(q, 'rb').read()).decode()
            return f'<div class="wp-photo" style="{st}"><img src="{p}" alt="{html.escape(name)}" draggable="false"></div>'
        a = it.get('art')
        if a in OWN:                                                 # drawn by the user or the agent: whole, no frame, standing where a theme picture would stand
            f, iw, ih = OWN[a]; k = min(w/1.5, h); _, x0, y0, x1, y1 = canvas(a); cw = k*1.5
            return f'<div class="wp-slot" style="{st}"><img class="wp-own" src="data:image/png;base64,{base64.b64encode(open(f, "rb").read()).decode()}" alt="{html.escape(name)}" draggable="false" style="left:{(w-cw)/2+x0*cw:.1f}px;top:{(h-k)/2+y0*k:.1f}px;width:{(x1-x0)*cw:.1f}px;height:{(y1-y0)*k:.1f}px"></div>'
        if a not in s.lib: s.stop(f'"{field}" art "{a}" is not in the theme library'+s.near(a, s.lib)+'. Use one of: '+', '.join(sorted(s.lib))+'. Or draw your own and write its path, e.g. "art": "media/bread.png"')
        s.slots += 1; g = s.lib[a]; return f'<div class="wp-slot" style="{st}"><div class="art-slot" data-artwork-slot="p{s.n}-{s.slots}" data-artwork-id="{a}" data-artwork-default="{a}" data-artwork-label="{html.escape(name)}"><img src="{g["data_url"]}" alt="{html.escape(g["name_"+s.L])}" draggable="false"></div></div>'
    def own(s, field, p):
        """"art": "media/bread.png" – a picture drawn for this deck."""
        q = os.path.join(s.base, p)
        if not os.path.isfile(q): s.stop(f'"{field}" picture not found: {p} (paths are relative to pages.json)')
        if p.rsplit('.', 1)[-1].lower() not in ('png', 'jpg', 'jpeg', 'webp'): s.stop(f'"{field}" picture must be png, jpg or webp: {p}')
        if q not in OWN:
            try: OWN[q] = cutout.cut(q)
            except cutout.Bad as e: s.stop(f'"{field}" picture {p} {e}.')
        return q
    @staticmethod
    def near(x, pool): m = difflib.get_close_matches(str(x), list(pool), 1, .5); return f' (did you mean "{m[0]}"?)' if m else ''

def J(ln): return '<br>'.join(html.escape(x, quote=False) for x in ln)
def slant(s, f, size):
    """Handwritten figures lean right; how far to move them left so the ink sits in the middle."""
    k = MET['hand']['ink']; return (k[s[0]][0]-(k[s[-1]][4]-k[s[-1]][2]))/2*size if f == 'hand' and s[0] in k and s[-1] in k else 0
def M(k, d=0): return f' data-m="{k} {int(d)}"'
PAIR = re.compile('([。，！？、；：])(?=[”’」』》）])'); KERN = '<span class="wp-k">\\1</span>'      # a full stop and the closing quotation mark after it share one square
def tx(tag, x, y, w, size, ln, font, color=INK, lh=1.4, align='left', m='', ls=0, cls='', more=''):
    """One editable text block at an exact place."""
    if isinstance(ln, str): ln = [ln]
    return f'<{tag} class="wp-t {cls}" data-edit="true"{m} style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;font:400 {size:g}px/{lh} {FF[font]};color:{color};text-align:{align}'+(f';letter-spacing:{ls}em' if ls else '')+f'{";"+more if more else ""}">{PAIR.sub(KERN, J(ln))}</{tag}>'
def im(c, name, x, y, w, h=None, m='', z=2, more=''): return f'<img class="wp-i" src="{c.art(name)}" alt="" draggable="false"{m} style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;'+(f'height:{h:.0f}px;' if h else '')+f'z-index:{z};{more}">'
def line2(x, y, w, color, op=.7): return f'<svg class="wp-i" style="left:{x:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:22px;z-index:3" viewBox="0 0 {w:.0f} 22" aria-hidden="true"><path d="M3 12C{w*.25:.0f} 2 {w*.55:.0f} 18 {w-5:.0f} 6M15 20C{w*.3:.0f} 12 {w*.65:.0f} 21 {w-18:.0f} 13" fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round" opacity="{op}"/></svg>'
def nat(h, k=''):
    """Mark what a native chart replaces in the downloaded PPTX; k = "series-point" when the piece is the picture that fills that bar."""
    return re.sub(r'<(svg|p) class="w', lambda m: f'<{m[1]} data-n="{k}" class="w', h)
def chart(**spec):
    """The figures behind a drawn chart, for the native chart in the PPTX. Nothing of it shows on the page."""
    return f'<i hidden data-chart="{html.escape(json.dumps(spec, ensure_ascii=False, separators=(",", ":")), quote=True)}"></i>'
def figures(shown, unit=''):
    """The number format that makes a native chart write its figures the way this page does: decimals, currency sign, unit."""
    dec = max((len(m[1]) for t in shown for m in [re.search(r'\.(\d+)', t)] if m), default=0); cur = next((m[0] for t in shown for m in [re.search('[£$€¥￥]', t)] if m), ''); pc = '%' if any(re.search('[%％]', t) for t in shown) else ''; u = pc or unit
    return (f'"{cur}"' if cur else '')+'#,##0'+('.'+'0'*dec if dec else '')+(f'"{u}"' if u else '')
def whole(c, t): return t.replace('\n', c.z('', ' '))
def curve(pts):
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(len(pts)-1): p0, p1, p2, p3 = pts[max(0, i-1)], pts[i], pts[i+1], pts[min(len(pts)-1, i+2)]; d += f'C{p1[0]+(p2[0]-p0[0])/6:.1f} {p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f} {p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d

# ------------------------------------------------------------------ paper background, same as pages 1–29
BL = dict(tr="M1590-40c120-105 289-59 311 35 152 1 197 143 113 244 9 131-135 182-208 126-91 65-203 5-211-96-114-25-97-174-5-204Z", bl="M-56 789C23 727 92 785 99 832 179 802 250 875 209 936 236 1014 141 1060 87 1012 8 1043-49 997-41 945-119 920-127 831-56 789Z",
 br="M1703 823C1759 778 1814 813 1844 848 1937 832 1982 909 1950 966 1988 1028 1936 1086 1875 1068 1818 1117 1748 1077 1749 1023 1688 1011 1656 957 1690 914 1656 876 1668 842 1703 823Z", tl="M-80-49C48-138 190-77 182 33 301 60 322 196 211 231 172 352 22 358-66 266Z", mid="M830 170C1010 60 1230 90 1390 150 1590 110 1790 230 1780 420 1900 560 1850 800 1680 850 1560 1010 1290 1000 1170 920 960 980 790 840 800 690 660 560 690 260 830 170Z")
SMALL = {'tr2': ' transform="translate(1920 0) scale(.7) translate(-1920 0)"', 'bl2': ' transform="translate(0 1080) scale(.74) translate(0 -1080)"', 'br2': ' transform="translate(1920 1080) scale(.8) translate(-1920 -1080)"'}      # quieter corners for pages that use the full width
def corners(n, pp, at=1):
    """Small clouds, changing from page to page. at="br": only the lower right corner, for pages whose content fills the upper right."""
    if at == "no": return ()
    if at == "br": return (("br2", "#d0afa3" if n % 2 else "#b8bea5", .16),)
    if PAPER[pp][1]: return tuple((('tr2' if k in ('tr', 'br') else 'bl2'), c, o) for k, c, o in PAPER[pp][2])
    P, Y, G = '#d0afa3', '#c6b08d', '#b8bea5'; a, b = ((Y, G), (G, None), (P, G), (Y, None), (G, P))[n % 5] if pp != 'pink' else ((Y, G), (P, None), (Y, None))[n % 3]
    return (('tr2', a, .15),)+((('bl2', b, .17),) if b else ())
def bg(i, fill, *blobs, dark=False):
    return f'''<svg class="wx-full wx-paper" viewBox="0 0 1920 1080" aria-hidden="true"><defs><filter id="wx{i}-grain"><feTurbulence type="fractalNoise" baseFrequency=".67" numOctaves="3" seed="{i}" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><filter id="wx{i}-wash" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="{i+7}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="14"/><feGaussianBlur stdDeviation="1.3"/></filter></defs><rect width="1920" height="1080" fill="{fill}"/>'''+''.join(f'<path d="{BL[k[:2] if k not in BL else k]}" fill="{col}" opacity="{o}" filter="url(#wx{i}-wash)"{SMALL.get(k, "")}/>' for k, col, o in blobs)+f'''<rect width="1920" height="1080" filter="url(#wx{i}-grain)" opacity=".038" style="mix-blend-mode:{'soft-light' if dark else 'multiply'}"/></svg>'''
PAPER = {   # name: (fill, dark, ink, sub, blobs)
 'cream': ('#f3eddf', 0, (('tr', '#d0afa3', .13), ('bl', '#b8bea5', .17))), 'sage': ('#e5e7d9', 0, (('tr', '#c6b08d', .13), ('bl', '#afb99a', .17))), 'pink': ('#eee2d9', 0, (('tr', '#cbb9a2', .14), ('bl', '#b8bea5', .17))),
 'beige': ('#ede7d9', 0, (('tl', '#bbc7a5', .16), ('br', '#d0afa3', .16))), 'brown': ('#805442', 1, (('bl', '#ba9272', .09), ('tr', '#d2b699', .07))), 'green': ('#56654f', 1, (('br', '#9ca78b', .08), ('tl', '#c6bd95', .06)))}
def head(c, d, w=1646, x=137, y=102, ink=INK, sub=SUB, lines=1):
    """Title and optional one-line note at the top left, same place and size as pages 1–29. Returns (html, bottom)."""
    if lines == 1 and ('\n' in d['title'] or width(d['title'], c.T, c.z(68, 80), -.025) > w): lines = 2      # a long title takes two smaller lines by itself
    s, ln = c.fit('title', d['title'], c.T, w, c.z(86, 100) if len(d['title']) < 10 or lines == 1 or w < 900 else c.z(74, 86), c.z(64, 74), lines, ls=-.025, title=True); lh = c.z(1.25, 1.1); o = tx('h2', x, y, w, s, ln, c.T, ink, lh, m=M('rise', 80), ls=-.025); b = y+s*lh*len(ln)
    if d.get('sub'): q, l2 = c.fit('sub', d['sub'], c.B, w, c.z(35, 31), c.z(32, 28), 1); o += tx('p', x, b+24, w, q, l2, c.B, sub, 1.5, m=M('rise', 170)); b += 24+q*1.5
    return o, b

LAYOUTS = {}
def layout(name, use, fields, paper='cream', example=None):
    def deco(fn): LAYOUTS[name] = dict(fn=fn, use=use, fields=fields, paper=paper, doc=(fn.__doc__ or '').strip()); return fn
    return deco
