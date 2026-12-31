"""Build an offline view from the two CSVs produced by tolerance.py."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
with (root/'tolerance.csv').open(encoding='utf-8-sig') as f:
    records = list(csv.DictReader(f))
with (root/'curves.csv').open(encoding='utf-8-sig') as f:
    curves = list(csv.DictReader(f))
out = {}
for mode in ('uniform_time', 'terminal'):
    for sigma in (0.15, 0.3, 0.6):
        arr = []
        for b in (0., 0.25, 0.5, 1., 2.):
            def match(row):
                return (row['readout'] == mode and float(row['sigma']) == sigma
                        and float(row['b']) == b)

            data = [x for x in curves if match(x) and float(x['d']) <= 1.5]
            assert [float(x['d']) for x in data] == [i/200 for i in range(301)]
            y = [round(float(x['Q']), 8) for x in data]
            z = {str(round(100*float(a['target']))):
                 float(a['d_star']) if a['d_star'] else None for a in records if match(a)}
            assert len(z) == 3 and all(v is None or 0 <= v <= 1.5 for v in z.values())
            arr.append([b, z, y])
        out[mode+str(sigma)] = arr
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name=viewport content="width=device-width,initial-scale=1">
<title>ICET｜外部分叉容限</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;padding:30px 18px;max-width:980px;background:#f6f6f2;color:#172f40;font:16px/1.7 system-ui,"Microsoft YaHei",sans-serif}header{font-size:13px;color:#126f69;font-weight:700;letter-spacing:2px}h1{line-height:1.3;font-size:clamp(24px,4vw,38px);margin:10px 0}section{background:#fff;border-radius:12px;border:1px solid #d7dedb;padding:18px}label{font-size:14px;color:#325560}select{display:block;padding:8px 12px;border:1px solid #aebdc0;border-radius:5px;background:#fff;font:inherit;color:#142d48;width:100%}.flex{display:flex;gap:10px;flex-wrap:wrap;margin:4px 0 14px}.flex>*{flex:1;min-width:140px}svg{width:100%;display:block;margin:6px auto;max-width:860px}text{fill:#274a5a;font:16px system-ui,sans-serif}article{font-size:14px;padding:10px;background:#f6f9f8;border-top:4px solid}b{font-size:23px;display:block}#explain{padding:11px 14px;border-left:3px solid #126f69;background:#eaf5ef}a{color:#006964}small{color:#516672}summary{cursor:pointer}p{margin:10px 0}
</style>
<header>ICET　/　双模块数学模型　·　非人体数据</header>
<h1>维持同一协调水平，能承受多大分叉？</h1>
<p>沿水平虚线读图。下方数字给出达标的最大输入差。圆点越靠右，达到同一概率标准时允许的外部输入差越大。可切换噪声、标准和观察时刻。</p>
<section>
<div class=flex>
<label>观察方式<select id="mode" onchange="render()"><option value="uniform_time">时段内均匀随机抽取一次</option><option value="terminal">只看终点</option></select></label>
<label>噪声强度 σ<select id="noise" onchange="render()"><option>0.15</option><option>0.3</option><option>0.6</option></select></label>
<label>协调概率标准<select id="criterion" onchange="render()"><option value="70">70%</option><option value="80" selected>80%</option><option value="90">90%</option></select></label>
</div><div id="metrics" class=flex></div>
<svg viewBox="0 0 810 423" role="img" aria-label="五条不同耦合强度下，协调概率随分叉增大下降的曲线"></svg>
<div id="explain" aria-live="polite"></div>
</section>
<p><strong>适用范围</strong>　两个模块从零开始，外部输入差在每次试验内恒定。观察时长 2，允许状态差 0.25，均为模型单位。图上展示 0 到 1.5，下载数据覆盖 0 到 3。图中协调表示两模块状态足够接近。人的共同体验需要另外测量。</p>
<small><a href="ICET_分叉容限命题.md">数学推导与因果检验</a>　·　<a href="tolerance.csv">90 组计算记录</a>　·　<a href="curves.csv">18,030 个曲线点</a></small>
<script>
const series=SERIES_DATA;
function render(){
 const el=z=>document.querySelector(z),d=series[el('#mode').value+el('#noise').value],q=el('#criterion').value;
 const colors=['#64518d','#2364a3','#05776c','#915c07','#b43521'],X=x=>74+460*x,Y=y=>360-313*y;
 const line=(x,y,z,v,h='#e1e8eb',dash='')=>'<line x1="'+x+'" y1="'+y+'" x2="'+z+'" y2="'+v+'" stroke="'+h+'" stroke-dasharray="'+dash+'"/>';
 const label=(x,y,z)=>'<text x="'+x+'" y="'+y+'" text-anchor="middle">'+z+'</text>';
 let s=label(113,26,'协调概率 Q');
 for(let i=0;i<=5;i++){let x=X(.3*i),y=Y(.2*i);s+=line(x,Y(1),x,Y(0))+label(x,385,(i*.3).toFixed(1))+line(X(0),y,X(1.5),y)+label(39,y+4,i*20+'%')}
 s+=label(418,415,'外部输入差 d（模型单位）')+line(X(0),Y(q/100),X(1.5),Y(q/100),'#223649','6 5');
 let cards='',n=0;
 d.forEach(([b,roots,ys],i)=>{
  let color=colors[i],v=roots[q];
  s+='<polyline stroke="'+color+'" stroke-width="3.5" fill="none" points="'+ys.map((y,j)=>X(j/200)+','+Y(y)).join(' ')+'"/>';
  if(v!==null){n++;s+=line(X(v),Y(q/100),X(v),Y(0),color,'4 4')+'<circle cx="'+X(v)+'" cy="'+Y(q/100)+'" r="6" fill="'+color+'" stroke="white" stroke-width="2"/>'}
  cards+='<article style="color:'+color+';border-color:'+color+'">耦合 b = '+b+'<b>'+(v===null?'未达标':v.toFixed(4))+'</b>输入差为零时<br>'+(ys[0]*100).toFixed(1)+'%</article>';
 });
 el('svg').innerHTML=s;el('#metrics').innerHTML=cards;
 el('#explain').textContent=n===5?'五种耦合均可达到 '+q+'% 标准。耦合越强，容限越高。':(5-n)+' 种耦合即使在零分叉时也达不到 '+q+'% 标准，不能把这种情况记成容限为零。';
}render()
</script></html>"""
(root/'分叉容限.html').write_text(html.replace('SERIES_DATA',json.dumps(out,separators=(',',':'))),encoding='utf8')
