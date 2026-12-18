"""Tạo biểu đồ báo cáo từ evidence đã lưu; không chạy benchmark."""
from __future__ import annotations
import json, html, statistics, zipfile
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

def c4_outcomes(groups, names):
    categories = [
        ('Cả hai thao tác thành công, dữ liệu đúng', '#047857', 'white'),
        ('Cả hai thao tác thành công, dữ liệu sai', '#b91c1c', 'white'),
        ('Checkout bị từ chối hợp lệ', '#eab308', '#1e293b'),
    ]
    per_run = []
    totals = []
    for group in groups:
        runs = []
        for trace in group['traceability']:
            relative = Path(trace['evidence_path'].replace('\\', '/')).relative_to('docs/phase2/evidence')
            with zipfile.ZipFile(E / relative) as archive:
                raw = json.loads(archive.read('w3/result.json'))
            rounds = raw['scenarios']['admin_stock_vs_checkout']['rounds']
            assert len(rounds) == 15
            counts = [0, 0, 0]
            for result in rounds:
                assert result['before'] == {'orders': 0, 'committed_quantity': 0, 'stock': 10, 'cart_items': 1}
                checkout, admin = result['responses']
                assert (checkout['actor_index'], admin['actor_index']) == (1, 2)
                state = result['after']
                if (checkout['http_status'], admin['http_status']) == (201, 200):
                    assert (state['orders'], state['committed_quantity'], state['cart_items']) == (1, 3, 0)
                    assert state['stock'] in (7, 17, 20)
                    counts[0 if state['stock'] in (17, 20) else 1] += 1
                elif (checkout['http_status'], admin['http_status']) == (409, 200):
                    assert checkout['body']['code'] == 'CONCURRENT_UPDATE'
                    assert state == {'orders': 0, 'committed_quantity': 0, 'stock': 20, 'cart_items': 1}
                    counts[2] += 1
                else:
                    raise ValueError(f'Kết quả C4 ngoài ba nhóm phân loại: {relative}, vòng {result["round"]}')
            runs.append({'zip': relative.as_posix(), 'counts': counts})
        assert len(runs) == 3
        totals.append([sum(run['counts'][i] for run in runs) for i in range(len(categories))])
        assert sum(totals[-1]) == 45
        assert totals[-1][1] == group['w3_scenarios']['admin_stock_vs_checkout']['total_invariant_violations']
        per_run.append(runs)
    return {
        'title': 'Kết quả khi quản trị viên cập nhật tồn kho đồng thời với checkout (C4)',
        'unit': 'vòng', 'labels': names, 'total_rounds': 45,
        'series': [
            {'label': label, 'color': color, 'text_color': text_color,
             'values': [total[i] for total in totals]}
            for i, (label, color, text_color) in enumerate(categories)
        ],
        'source': 'w3/result.json trong các ZIP được liệt kê theo từng phiên',
        'per_run': per_run,
        'note': 'Ba phiên Intel × 15 vòng mỗi cấu hình. Tỷ lệ thuộc kịch bản chủ động gây tranh chấp, chưa đại diện cho tải thông thường.',
    }

def draw_stacked(d):
    w, h = 900, 420
    left, right, top, bottom = 60, 30, 100, 80
    plot_height = h - top - bottom
    step = (w - left - right) / len(d['labels'])
    scale = plot_height / d['total_rounds']
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(d["title"])}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="30" font-size="17" font-family="sans-serif" font-weight="bold">{html.escape(d["title"])}</text>',
    ]
    for x, series in zip((60, 345, 630), d['series']):
        parts += [f'<rect x="{x}" y="53" width="14" height="14" rx="2" fill="{series["color"]}"/>',
                  f'<text x="{x+20}" y="64" font-size="12" font-family="sans-serif">{html.escape(series["label"])}</text>']
    for tick in range(0, d['total_rounds'] + 1, 15):
        y = h - bottom - tick * scale
        parts += [f'<line x1="{left}" x2="{w-right}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e2e8f0"/>',
                  f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" font-size="12" font-family="sans-serif">{tick}</text>']
    for i, label in enumerate(d['labels']):
        x = left + (i + .5) * step
        y = h - bottom
        for series in d['series']:
            count = series['values'][i]
            if count == 0:
                continue
            height = count * scale
            y -= height
            parts += [f'<rect x="{x-65:.1f}" y="{y:.1f}" width="130" height="{height:.1f}" fill="{series["color"]}"><title>{html.escape(series["label"])}: {count}/45 vòng</title></rect>',
                      f'<text x="{x:.1f}" y="{y+height/2+4:.1f}" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="{series["text_color"]}">{count}</text>']
        parts.append(f'<text x="{x:.1f}" y="{h-bottom+22}" text-anchor="middle" font-size="13" font-family="sans-serif">{html.escape(label)}</text>')
    parts += [f'<text x="{left}" y="86" font-size="11" font-family="sans-serif">Số vòng</text>',
              f'<text x="{left}" y="{h-22}" font-size="11" font-family="sans-serif">{html.escape(d["note"])}</text>', '</svg>']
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
    specs['c4-outcomes'] = c4_outcomes(g, names)
    specs['cart-add-409']=chart('','Phản hồi 409 khi thêm giỏ','lần / 3 phiên',names,[x['w2_cart_add_conflicts_and_log_mentions']['total_409'] for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Tổng ba phiên; mẫu số request khác nhau giữa nhóm.')
    for work,label in [('w1','read'),('w2','write')]:
        specs[f'queries-per-request-{label}']=chart('','MySQL Queries trên mỗi request '+('đọc' if work=='w1' else 'ghi'),'Queries/request',names,[x['sql_queries_per_request'][work]['across_runs']['median'] for x in g],'G6-CA/AGGREGATION_EVALUATION.json','Trung vị ba phiên; status counter, không phải SELECT của endpoint.')
    sql=json.loads((E/'g2.3/2026-11-19/query/q1-order-listing.json').read_text(encoding='utf-8'))
    measures=sql['measurements']
    specs['sql-query-count']=chart('','SELECT danh sách đơn trước cải tiến','captured SELECT', [f"Trang {m['page_size']}" for m in measures],[m['sql_statement_count'] for m in measures],'g2.3/2026-11-19/query/q1-order-listing.json','Mỗi cột gồm một SELECT version; ứng dụng tương ứng 3/7/22/52.')
    (H/'chart-data.json').write_text(json.dumps({'charts':specs},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    for name,d in specs.items(): (H/(name+'.svg')).write_text(draw_stacked(d) if 'series' in d else draw(d),encoding='utf-8')
if __name__=='__main__': main()
