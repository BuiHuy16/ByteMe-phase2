"""Tạo biểu đồ báo cáo từ evidence đã lưu; không chạy benchmark."""
from __future__ import annotations
import json, html, statistics
from pathlib import Path
H=Path(__file__).resolve().parent
E=H.parent.parent/'evidence'
D=json.loads((E/'G6-CA/AGGREGATION_EVALUATION.json').read_text(encoding='utf-8'))
GROUPS=[('BEFORE','Ban đầu','#64748b'),('AFTER_v1','Trung gian','#2563eb'),('AFTER_v2','Hoàn thiện','#059669')]

def median_run(group,work,operation,field):
    d=group['w1_w2_operations'][work][operation]['per_run']
    return statistics.median(v[field] for v in d.values())

def chart(name,title,unit,labels,values,source,note):
    assert len(labels)==len(values)
    data={'title':title,'unit':unit,'labels':labels,'values':values,'source':source,'note':note}
    return data

def checkout_guard(pct):
    return 52.591 if pct == 'p95' else 76.844

def draw(d):
    n=len(d['labels']); w=max(760,160+n*110); h=380; left=70; top=56; bottom=104; usable=w-left-30
    points=d.get('per_run', [])
    vmax=max(d['values']+[v for group in points for v in group]+[d.get('guard',0),1])*1.15
    xstep=usable/n; parts=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(d["title"])}">', '<rect width="100%" height="100%" fill="white"/>',f'<text x="{left}" y="30" font-size="18" font-family="sans-serif" font-weight="bold">{html.escape(d["title"])}</text>']
    for tick in range(5):
        val=vmax*tick/4; y=top+(h-top-bottom)*(1-tick/4)
        parts += [f'<line x1="{left}" x2="{w-30}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e2e8f0"/>',f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" font-size="11" font-family="sans-serif">{val:.1f}</text>']
    if d.get('guard') is not None:
        guard=d['guard']; gy=top+(h-top-bottom)*(1-guard/vmax)
        parts += [f'<line x1="{left}" x2="{w-30}" y1="{gy:.1f}" y2="{gy:.1f}" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4"/>',f'<text x="{w-35}" y="{gy-5:.1f}" text-anchor="end" font-size="11" font-family="sans-serif" fill="#b91c1c">Ngưỡng {guard:.3f} ms</text>']
    for i,(lab,val) in enumerate(zip(d['labels'],d['values'])):
        x=left+i*xstep+xstep*.2; bw=xstep*.6; y=top+(h-top-bottom)*(1-val/vmax); bh=h-bottom-y
        color=('#64748b','#2563eb','#059669')[i%3]
        parts += [f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{color}"/>',f'<text x="{x+bw/2:.1f}" y="{y-7:.1f}" text-anchor="middle" font-size="11" font-family="sans-serif">{val:.2f}</text>',f'<text x="{x+bw/2:.1f}" y="{h-bottom+20}" text-anchor="middle" font-size="11" font-family="sans-serif">{html.escape(lab)}</text>']
        if points:
            for j,run_value in enumerate(points[i]):
                px=x+bw*(j+1)/4; py=top+(h-top-bottom)*(1-run_value/vmax)
                parts += [f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="white" stroke="#111827" stroke-width="1.5"><title>Phiên {j+1}: {run_value:.3f} {html.escape(d["unit"])}</title></circle>']
    parts += [f'<text x="{left}" y="{h-48}" font-size="11" font-family="sans-serif">Đơn vị: {html.escape(d["unit"])}</text>',f'<text x="{left}" y="{h-28}" font-size="11" font-family="sans-serif">{html.escape(d["note"])}</text>','</svg>']
    return '\n'.join(parts)+'\n'

def main():
    g=[D['groups'][key] for key,_,_ in GROUPS]; names=[label for _,label,_ in GROUPS]
    specs={}
    for op,work,label in [('order-list','w1','Danh sách đơn'),('checkout','w2','Thanh toán')]:
        operation='order_list' if op=='order-list' else 'checkout'
        for pct in ('p95','p99'):
            key=f'{op}-{pct}'
            specs[key]=chart(key,f'{label}: {pct} theo cấu hình','ms',names,[median_run(x,work,operation,f'latency_{pct}_ms') for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Trung vị của ba percentile theo từng phiên Intel; không gộp request.')
            specs[key]['per_run']=[[v[f'latency_{pct}_ms'] for v in x['w1_w2_operations'][work][operation]['per_run'].values()] for x in g]
            if op=='checkout': specs[key]['guard']=checkout_guard(pct)
    specs['order-list-throughput']=chart('','Danh sách đơn: tốc độ yêu cầu','request/giây',names,[median_run(x,'w1','order_list','request_rate_rps') for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Trung vị ba phiên; workload đọc khóa tốc độ khoảng 5 request/giây.')
    specs['checkout-throughput']=chart('','Thanh toán: tốc độ yêu cầu','request/giây',names,[median_run(x,'w2','checkout','request_rate_rps') for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Trung vị ba phiên; workload ghi không khóa tốc độ.')
    specs['concurrency-violations']=chart('','Vi phạm tồn kho khi quản trị viên và thanh toán','vòng / 45',names,[x['w3_scenarios']['admin_stock_vs_checkout']['total_invariant_violations'] for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Cùng giao thức chính thức; 15 vòng mỗi phiên, ba phiên mỗi nhóm.')
    specs['cart-add-409']=chart('','Phản hồi 409 khi thêm giỏ','lần / 3 phiên',names,[x['w2_cart_add_conflicts_and_log_mentions']['total_409'] for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Tổng ba phiên; mẫu số request khác nhau giữa nhóm.')
    for work,label in [('w1','read'),('w2','write')]:
        specs[f'queries-per-request-{label}']=chart('','MySQL Queries trên mỗi request '+('đọc' if work=='w1' else 'ghi'),'Queries/request',names,[x['sql_queries_per_request'][work]['across_runs']['median'] for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Trung vị ba phiên; status counter, không phải SELECT của endpoint.')
    sql=json.loads((E/'g2.3/2026-11-19/query/q1-order-listing.json').read_text(encoding='utf-8'))
    measures=sql['measurements']
    specs['sql-query-count']=chart('','SELECT danh sách đơn trước cải tiến','captured SELECT', [f"Trang {m['page_size']}" for m in measures],[m['sql_statement_count'] for m in measures],'g2.3/2026-11-19/query/q1-order-listing.json','Mỗi cột gồm một SELECT version; ứng dụng tương ứng 3/7/22/52.')
    (H/'chart-data.json').write_text(json.dumps({'charts':specs},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for name,d in specs.items(): (H/(name+'.svg')).write_text(draw(d),encoding='utf-8')
if __name__=='__main__': main()
