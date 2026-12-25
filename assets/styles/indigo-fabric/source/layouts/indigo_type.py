"""字体搭配。ld/hd = 大字的西文/中文，lt/ht = 小字的西文/中文；css 里只放和字体有关的大小、字距。
四个字体都是开源字体（Bodoni Moda、Noto Serif SC，SIL OFL 1.1）截取子集后改了名，文件在主题的 fonts/ 里。"""
V = {
 '宋': dict(ld='Bodoni', hd='SongTitle', lt='BodoniText', ht='SongText', css='.indigo .yr{font-size:318px;letter-spacing:-.035em}.indigo h1{font-size:112px;letter-spacing:.02em}.indigo .big{font-size:290px;letter-spacing:-.03em}'),
}
FAM = {'Bodoni': 'Indigo Bodoni 2', 'BodoniText': 'Indigo Bodoni Text 2', 'SongText': 'Indigo Song Text 2', 'SongTitle': 'Indigo Song Title 2'}      # 字形改过就要换号：WPS 按名字记住旧字体
def fam(n): return FAM[n]
def css(k):
    v = V[k]; f = lambda a, b: f'"{fam(v[a])}","{fam(v[b])}"'
    return f'.slide.indigo{{font-family:{f("lt","ht")}}}.slide.indigo :is(.yr,.big,h1,h2,.nm,.mo,.mo small,.no,.ti,.rt,.rt small,.wn,.wn small,.fx,.sn,.sc,.tb td,.nu){{font-family:{f("ld","hd")};font-weight:400}}.slide.indigo .big small{{font-family:{f("ld","hd")};font-weight:400}}.slide.indigo text{{font-weight:400!important}}' + f'.slide.indigo .tb .why{{font-family:{f("lt","ht")}}}' +f'.slide.indigo .gx{{font-family:{f("lt","ht")}}}'+ v['css']
def faces(k): return sorted({V[k][x] for x in ('ld', 'hd', 'lt', 'ht')})
def theme(k): v = V[k]; return dict(head=fam(v['hd']), headLatin=fam(v['ld']), body=fam(v['ht']), bodyLatin=fam(v['lt']))
