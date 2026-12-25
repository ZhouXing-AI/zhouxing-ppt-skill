"""素材库 30 幅：名字、分类；页面上的可替换配图位。图在主题的 graphics/ 里。"""
from html import escape
LIB = [('reel','reel','线轴','Thread Reel','thread'),('yarn','yarn','线团','Ball of Yarn','thread'),('skeins','skeins','绞线','Hanging Skeins','thread'),('tassel','tassel','流苏','Tassel','thread'),('shuttle','shuttle','梭子','Loom Shuttle','thread'),('tie','knot','绳结','Rope Knot','thread'),('loop','infinity','无限绳','Endless Rope','thread'),
 ('rolls','rolls','布卷','Fabric Rolls','cloth'),('stairs','steps','叠布台阶','Folded Steps','cloth'),('darn','mend','织补','Mended Cloth','cloth'),('knit','knit','织片','Knitting','cloth'),('flag','flag','小旗','Pennant','cloth'),('plane','plane','布飞机','Cloth Plane','cloth'),('heart','heart','布心','Stitched Heart','cloth'),('zipper','zipper','拉链','Zipper','cloth'),
 ('shears','scissors','剪刀','Scissors','tool'),('measure','tape-measure','卷尺','Tape Measure','tool'),('cushion','pincushion','针插','Pincushion','tool'),('glassy','magnifier','放大镜','Magnifier','tool'),('hoop','hoop','绣绷','Embroidery Hoop','tool'),('basin','vat','染缸','Dye Vat','tool'),
 ('rosette','rosette','缎带花','Rosette','sign'),('bow','bow','蝴蝶结','Ribbon Bow','sign'),('tag','tag','吊牌','Checked Tag','sign'),('askq','question','红绳问号','Question Rope','sign'),('target','target','靶子','Rope Target','sign'),('bulb','bulb','灯泡','Thread Bulb','sign'),('button','button','扣子','Button','sign'),('cards','colour-fan','色卡扇','Colour Fan','sign'),('book','books','线装书','Thread-bound Books','sign')]
NAMES = {f: (zh, en) for _, f, zh, en, _ in LIB}
DEFAULT = {'prose': 'books', 'big-number': 'colour-fan', 'qa': 'knit', 'questions': 'question'}      # 有配图位的版式 → 默认配图；pages.json 里写 artwork 换别的
PICK = [None]
def pick(layout, name):
    """这一页用哪幅：没写就用默认的；写错名字就停下来"""
    from indigo_schema import PageError
    if name is not None:
        name = str(name).removeprefix('indigo-').removesuffix('.webp')
        if name not in NAMES: raise PageError(f'"artwork" is "{name}", but the library has no such picture. Choose one of: ' + ', '.join(sorted(NAMES)))
    PICK[0] = name or DEFAULT[layout]
def ART(slot, file, x, y, w, h, en=False):
    """可替换的配图位：图按比例放进 x、y、w、h 这个框，居中"""
    use = PICK[0] or file; al = escape(NAMES[use][1 if en else 0]); lb = 'Main artwork' if en else '主图'
    return f'<div class="abs reveal artwork-slot" data-artwork-slot="{slot}" data-artwork-id="indigo-{use}" data-artwork-default="indigo-{use}" data-artwork-label="{lb}" role="img" aria-label="{al}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{{{{lib_{use}}}}}" alt="{al}" draggable="false"></div>'
