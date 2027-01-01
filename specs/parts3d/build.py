#!/usr/bin/env python3
"""3D 파츠 페이지(parts3d.html)와 목록(specs/parts3d/parts3d.json)을 만든다.
  python3 specs/parts3d/build.py <엔진 저장소의 asset_parts 폴더>
파츠 그림과 GLB 원본은 엔진 저장소(drawing_lab_engine_part02)에 있고, 여기에는 구성표만 WebP로 줄여 둔다."""
import json,os,sys
from PIL import Image
A=sys.argv[1];R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
WHO=[('haru','하루'),('moa','모아'),('sia','시아'),('teacher','작화선생')];G='https://github.com/adminmrobo/drawing_lab_engine_part02';B='asset-parts'
GR=[('얼굴',['face','eye','ear','neck']),('머리카락',['hair_front','hair_side','hair_back','hair_base','hair_bun','hair_ahoge']),('장식',['headband','ribbon','earring','pencil']),('몸',['torso','upperarm','forearm','hand','thigh','shin','foot']),('옷',['tee','shorts'])]
D={k:json.load(open(f'{A}/{k}/parts.json')) for k,_ in WHO};J=[];NM={}
for k,n in WHO:
    im=Image.open(f'{A}/{k}/sheet.png').convert('RGB');im.thumbnail((2000,1250),Image.LANCZOS);im.save(f'{R}/images/parts3d/{k}_sheet.webp',quality=90,method=6)
    P=D[k]['parts'];J.append(dict(key=k,name=n,sheet=f'images/parts3d/{k}_sheet.webp',glb=f'{G}/raw/{B}/asset_parts/{k}/{k}_parts.glb',glb_mb=round(os.path.getsize(f'{A}/{k}/{k}_parts.glb')/1e6,1),parts=[dict(name=p,name_ko=e['name_ko'],front='image_front' in e,back='image_back' in e,mesh='mesh' in e,joint=e.get('joint'),size_cm_3d=e.get('size_cm_3d')) for p,e in P.items()]))
    for p,e in P.items():
        b=p[:-2] if p[-2:] in('_L','_R') else p;o=NM.setdefault(b,dict(ko=e['name_ko'].replace(' 왼쪽','').replace(' 오른쪽',''),s=set(),who={}))
        if p!=b:o['s'].add(p[-1])
        w=o['who'].setdefault(k,set())
        for a,c in(('image_front','앞'),('image_back','뒤'),('mesh','3D')):
            if a in e:w.add(c)
json.dump(dict(version='1.0',date='2027-01-01',source=f'{G}/tree/{B}/asset_parts',unit='m',axes='Y 위, +Z 앞, +X 캐릭터 왼쪽',characters=J),open(f'{R}/specs/parts3d/parts3d.json','w'),ensure_ascii=False,indent=1)
assert set(NM)=={x for _,v in GR for x in v},set(NM)^{x for _,v in GR for x in v}
rows=''
for g,v in GR:
    for i,b in enumerate(v):
        o=NM[b];nm=b+('_'+'/'.join(sorted(o['s'])) if o['s'] else '');rows+='<tr>'+(f'<th rowspan="{len(v)}" scope="rowgroup">{g}</th>' if not i else '')+f'<td><code>{nm}</code></td><td>{o["ko"]}</td>'+''.join('<td>'+(' · '.join(c for c in('앞','뒤','3D') if c in o['who'].get(k,())) or '<span class="no">없음</span>')+'</td>' for k,_ in WHO)+'</tr>\n'
cards=''.join(f'''<article class="card" id="{c['key']}"><h2>{c['name']} <small>파츠 {len(c['parts'])}개</small></h2>
<a href="{c['sheet']}"><img src="{c['sheet']}" alt="{c['name']}의 파츠 구성표: 2D 앞 파츠, 2D 뒤 파츠, 분해한 3D 파츠, 조립한 3D 앞뒤 모습" width="2000" height="1250" loading="lazy"></a>
<p class="dl"><a class="btn" href="{c['glb']}">3D 파일 받기 (GLB, {c['glb_mb']}MB)</a> <a class="btn" href="{G}/tree/{B}/asset_parts/{c['key']}">파츠 그림 폴더</a> <a class="btn" href="{G}/blob/{B}/asset_parts/{c['key']}/parts.json">parts.json</a></p></article>
''' for c in J)
T=f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>초파리 연구실 · 3D 파츠</title>
<meta name="description" content="하루·모아·시아·작화선생의 전신을 같은 이름의 2D 파츠와 3D 파츠로 나눈 구성표">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{--bg:#f4f2ee;--panel:#fff;--fg:#1d1b20;--mute:#6b6670;--line:#e2ded8;--mono:"JetBrains Mono",ui-monospace,monospace}}
*{{box-sizing:border-box}}html,body{{margin:0}}body{{background:var(--bg);color:var(--fg);font-family:"IBM Plex Sans KR",system-ui,sans-serif;font-size:15px;line-height:1.6;word-break:keep-all;overflow-wrap:anywhere}}
a{{color:inherit}}header,main,footer{{max-width:1360px;margin:0 auto;padding:0 32px}}header{{padding-top:40px;padding-bottom:16px}}
.eyebrow{{font-family:var(--mono);font-size:12px;letter-spacing:.08em;color:var(--mute);text-transform:uppercase}}h1{{font-size:32px;margin:8px 0}}
.lede{{color:var(--mute);max-width:820px;margin:0}}.links{{font-size:14px;margin:10px 0 0}}
nav{{position:sticky;top:0;z-index:4;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 32px;display:flex;gap:8px;flex-wrap:wrap}}
nav a,.btn{{border:1px solid var(--line);background:var(--panel);padding:6px 14px;border-radius:999px;text-decoration:none;display:inline-block}}nav a:hover,.btn:hover{{border-color:var(--fg)}}
.card,.box{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:16px 20px;margin:20px 0;scroll-margin-top:64px}}h2{{font-size:20px;margin:0 0 10px}}h2 small{{font-weight:400;font-size:14px;color:var(--mute)}}
.card img{{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:8px}}.dl{{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0 0;font-size:14px}}
.box ul{{margin:0;padding-left:20px}}.box li{{margin:4px 0}}.tw{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;min-width:760px;font-size:14px}}th,td{{border-bottom:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}}thead th{{border-bottom:2px solid var(--fg)}}code{{font-family:var(--mono);font-size:13px}}.no{{color:#8b8690}}
footer{{padding-top:8px;padding-bottom:40px;color:var(--mute);font-size:13.5px}}@media(max-width:640px){{header,main,footer{{padding-left:16px;padding-right:16px}}nav{{padding:10px 16px}}h1{{font-size:26px}}.card,.box{{padding:12px}}}}
</style></head><body>
<header><div class="eyebrow">Fruit Fly Lab · 3D Asset Parts v1.0</div>
<h1>3D 파츠</h1>
<p class="lede">하루·모아·시아·작화선생의 전신을 머리카락, 얼굴, 팔다리, 옷으로 나눈 자료입니다. 2D 그림과 3D 모형이 같은 파츠 이름을 씁니다.</p>
<p class="links"><a href="index.html">← 표정 라이브러리</a> · <a href="characters3d.html">3D 설정</a> · <a href="sheets.html">설정 시트</a> · <a href="hair.html">헤어</a> · <a href="specs/parts3d/parts3d.json">parts3d.json</a> · <a href="{G}/tree/{B}/asset_parts">원본 저장소</a></p></header>
<nav aria-label="캐릭터 고르기">{''.join(f'<a href="#{k}">{n}</a>' for k,n in WHO)}<a href="#names">파츠 이름</a><a href="#spec">3D 규격</a></nav>
<main>
{cards}<section class="box" id="names"><h2>파츠 이름</h2><p class="lede">L은 캐릭터의 왼쪽, R은 오른쪽입니다. '앞'과 '뒤'는 2D 그림, '3D'는 GLB 안의 모형이 있다는 뜻입니다.</p>
<div class="tw"><table><thead><tr><th scope="col">묶음</th><th scope="col">이름</th><th scope="col">뜻</th>{''.join(f'<th scope="col">{n}</th>' for _,n in WHO)}</tr></thead><tbody>
{rows}</tbody></table></div></section>
<section class="box" id="spec"><h2>3D 규격</h2><ul>
<li>길이 단위는 미터이고, 위는 +Y, 앞은 +Z, 캐릭터의 왼쪽은 +X입니다. 팔을 약 40도 내린 쉬는 자세입니다.</li>
<li>파츠마다 기준점이 관절 자리에 있어, 관절을 돌리면 파츠가 통째로 움직입니다. 부드럽게 굽는 가중치는 없습니다.</li>
<li>모아의 머리띠와 작화선생의 연필은 기준 전신 그림에 없어, 2D는 다른 설정 시트에서 크기를 맞춰 옮겼습니다.</li>
<li>시아와 작화선생의 뒤 그림은 정수리 위가 잘려 있어 다른 시트의 뒷모습으로 메웠습니다.</li>
<li>머리 두께와 귀 자리는 옆모습 시트와 견주었습니다(<a href="{G}/blob/{B}/asset_parts/SIDE_CHECK.md">비교 기록</a>). 몸통과 다리의 앞뒤 두께는 아직 그림으로 확인하지 못했습니다.</li>
</ul></section></main>
<footer>글 · 안상선 ((주)M-Robo 대표) · <a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">저자 소개</a> · 2027-01-01 · 그림 수위는 <a href="specs/CONTENT_RATING.md">공통 수위 기준</a>을 따릅니다.</footer>
</body></html>
'''
open(f'{R}/parts3d.html','w').write(T);print({c['key']:len(c['parts']) for c in J},len(NM))
