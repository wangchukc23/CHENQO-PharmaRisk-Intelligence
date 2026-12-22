"""CHENQO Stage 09F.7 — controlled Excel report generation."""
from pathlib import Path
from datetime import datetime
import csv, json, hashlib, shutil, math
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.formatting.rule import CellIsRule
from openpyxl.chart import BarChart, Reference

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'reports/executive'
EVIDENCE = REPORT / 'evidence'
ARCHIVE = ROOT / 'reports/validation' / ('Stage09F7_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
ARCHIVE.mkdir(parents=True)
OUTPUT = REPORT / 'CHENQO_Executive_Report.xlsx'
STAGED = ARCHIVE / OUTPUT.name
NAVY, TEAL, WHITE = '102B40', '168B91', 'FFFFFF'
checks, hashes = [], {}

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def source(p):
    p = p.resolve()
    hashes.setdefault(p, digest(p))
    return p

def check(name, ok):
    checks.append({'control': name, 'status': 'PASS' if ok else 'FAIL'})
    print(f"[{checks[-1]['status']}] {name}", flush=True)

def read_json(p):
    return json.loads(source(p).read_text(encoding='utf-8-sig'))

FILES = [
('01_enterprise_performance','Enterprise Performance'),('02_monthly_performance','Monthly Performance'),('03_geographic_risk','Geographic Risk'),('04_country_exposure','Country Exposure'),('05_supplier_risk_register','Supplier Risk Register'),('06_product_risk_register','Product Risk Register'),('07_priority_suppliers','Priority Suppliers'),('08_priority_products','Priority Products'),('09_risk_distribution','Risk Distribution'),('10_risk_dimension_analysis','Risk Dimensions'),('11_inventory_vulnerability','Inventory Vulnerability'),('12_simulation_scenarios','Simulation Scenarios'),('13_strategy_comparison','Strategy Comparison'),('14_recommended_strategies','Recommended Strategies'),('15_economic_strategy_analysis','Economic Strategy Analysis'),('16_predictive_model_performance','Predictive Performance'),('17_predictive_feature_importance','Feature Importance'),('18_review_capacity','Review Capacity'),('19_predictive_risk_distribution','Predictive Risk'),('20_predictive_data_partitions','Data Partitions'),('21_financial_exposure','Financial Exposure')]

def convert(s):
    if s == '': return None
    if s.lower() in ('true','false'): return s.lower() == 'true'
    try:
        n = float(s)
        if math.isfinite(n): return int(n) if n.is_integer() else n
    except ValueError: pass
    return s

def fmt(h):
    if h.endswith('_usd'): return '$#,##0.00;[Red]($#,##0.00)'
    if h.endswith('_pct') or h.endswith('_pp'): return '0.00"%"' if h.endswith('_pct') else '0.00" pp"'
    if h in ('accuracy','precision','recall','f1_score','balanced_accuracy','roc_auc','pr_auc','brier_score','threshold','average_probability','average_predicted_probability','supplier_hhi','weight'): return '0.0000'
    return '#,##0.00' if 'score' in h or 'risk' in h or 'rate' in h or 'average' in h or 'share' in h else '#,##0.####'

def title(ws, text, width=8):
    ws.sheet_view.showGridLines = False
    ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=width)
    c=ws.cell(1,1,text); c.fill=PatternFill('solid',fgColor=NAVY); c.font=Font(name='Calibri',size=18,bold=True,color=WHITE)
    ws.row_dimensions[1].height=32
    ws.cell(2,1,'Synthetic demonstration data | '+datetime.now().strftime('%d %B %Y'))
    ws.cell(3,1,'Back to dashboard').hyperlink="#'Executive Dashboard'!A1"
    ws.cell(3,1).style='Hyperlink'

def table_sheet(ws, headers, rows, name):
    title(ws,ws.title,min(max(len(headers),4),8))
    ws.append([])
    for j,h in enumerate(headers,1): ws.cell(5,j,h)
    for i,row in enumerate(rows,6):
        for j,v in enumerate(row,1):
            c=ws.cell(i,j,v)
            if isinstance(v,str): c.data_type='s'
            if isinstance(v,(int,float)) and not isinstance(v,bool): c.number_format=fmt(headers[j-1])
    for j,h in enumerate(headers,1):
        c=ws.cell(5,j); c.fill=PatternFill('solid',fgColor=TEAL); c.font=Font(bold=True,color=WHITE); c.alignment=Alignment(wrap_text=True,vertical='center')
        ws.column_dimensions[get_column_letter(j)].width=min(42,max(15,len(h)+2,max((len(str(r[j-1])) for r in rows[:100]),default=0)+2))
        if h.endswith('_risk_score') and rows:
            for op,formula,color in [('greaterThanOrEqual',['75'],'FECACA'),('between',['50','74.999999'],'FED7AA')]:
                ws.conditional_formatting.add(f'{get_column_letter(j)}6:{get_column_letter(j)}{5+len(rows)}',CellIsRule(operator=op,formula=formula,fill=PatternFill('solid',fgColor=color)))
    ws.row_dimensions[5].height=32
    ws.freeze_panes='B6'
    if rows:
        t=Table(displayName=name,ref=f'A5:{get_column_letter(len(headers))}{5+len(rows)}'); t.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True); ws.add_table(t)

def main():
    wb=Workbook(); dash=wb.active; dash.title='Executive Dashboard'
    actions=wb.create_sheet('Management Actions'); guide=wb.create_sheet('Workbook Guide')
    findings=read_json(EVIDENCE/'executive_findings.json')
    for filename in ('evidence_summary.json','markdown_report_summary.json','pdf_report_summary.json'):
        check(filename+' validated',read_json(EVIDENCE/filename).get('technical_validation_passed') is True)
    manifest=source(EVIDENCE/'source_manifest.csv')
    with manifest.open(encoding='utf-8-sig',newline='') as f:
        for row in csv.DictReader(f):
            p=source(ROOT/row['relative_path']); check('Evidence fingerprint: '+p.name,hashes[p]==row['sha256'])
    expected={}
    for i,(filename,name) in enumerate(FILES,1):
        p=source(REPORT/'tables'/f'{filename}.csv')
        with p.open(encoding='utf-8-sig',newline='') as f:
            reader=csv.reader(f); headers=next(reader); rows=[[convert(v) for v in r] for r in reader]
        check(name+' source structure',bool(rows) and len(set(headers))==len(headers) and all(len(r)==len(headers) for r in rows))
        table_sheet(wb.create_sheet(name),headers,rows,f'Evidence{i:02}'); expected[name]=(headers,rows)
    title(dash,'CHENQO | Executive Dashboard'); dash['A3']='Executive reporting | Version 1.0.0'; dash['A4']='Cheki Wangchuk'
    for col in 'ABCDEFGH': dash.column_dimensions[col].width=22
    dash.column_dimensions['A'].width=39
    metrics=[('Shipments','enterprise','total_shipments'),('Disruption rate (%)','enterprise','disruption_rate_pct'),('Shipment fill rate (%)','enterprise','shipment_fill_rate_pct'),('Procurement value (USD)','enterprise','total_shipment_value_usd'),('Enterprise risk score','risk','enterprise_risk_score'),('High / critical suppliers','risk','high_or_critical_suppliers'),('High / critical products','risk','high_or_critical_products'),('Stocked-out products','risk','products_stocked_out'),('Severe scenario baseline (USD)','simulation','worst_baseline_impact_usd'),('Mitigated impact (USD)','simulation','mitigated_impact_usd'),('Champion ROC-AUC','predictive','roc_auc'),('Champion average precision','predictive','average_precision')]
    for i,(label,group,key) in enumerate(metrics,6):
        dash.cell(i,1,label); c=dash.cell(i,2,findings[group][key]); c.number_format=fmt(key); c.font=Font(bold=True,color=NAVY,size=13); c.fill=PatternFill('solid',fgColor='E8F4F4')
    dash['A19']='Scenario economic savings (USD)'; dash['B19']='=B14-B15'; dash['B19'].number_format='$#,##0.00'
    dash['A20']='Model use: research and demonstration only.'
    for anchor, sheetname, category, values, heading in [('D6','Risk Distribution','risk_level',['supplier_count','product_count'],'Risk distribution'),('D22','Economic Strategy Analysis','scenario_name',['baseline_impact_usd','total_economic_impact_usd'],'Scenario economic impact')]:
        ws=wb[sheetname]; headers,rows=expected[sheetname]; chart=BarChart(); chart.title=heading; chart.type='bar'; chart.width=21; chart.height=10
        for v in values:
            j=headers.index(v)+1; chart.add_data(Reference(ws,min_col=j,min_row=5,max_row=5+len(rows)),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=headers.index(category)+1,min_row=6,max_row=5+len(rows))); dash.add_chart(chart,anchor)
    table_sheet(actions,['Priority','Proposed action','Suggested owner','Time horizon'],[['P1','Review safety stock and stockouts','Inventory planning','0–30 days'],['P1','Review high-risk products and emergency procurement','Procurement / Risk','0–30 days'],['P2','Review high-risk suppliers and sourcing concentration','Procurement','30–90 days'],['P2','Improve delivery reliability','Logistics','30–90 days'],['P3','Validate predictive models with real data','Analytics','90–365 days']],'ManagementActions')
    title(guide,'Workbook Guide'); guide.column_dimensions['A'].width=40; guide.column_dimensions['B'].width=85
    guide['A5']='Worksheet'; guide['B5']='Purpose'; guide['A6']='Data classification'; guide['B6']='Synthetic demonstration; not operational forecasts or realized losses.'
    guide['A7']='Units'; guide['B7']='USD amounts; _pct columns use percentage points (0–100); model metrics generally use 0–1.'
    guide['A8']='Source'; guide['B8']='reports/executive/tables and evidence; snapshot of validated project outputs.'
    for i,ws in enumerate(wb.worksheets,10):
        c=guide.cell(i,1,ws.title); c.hyperlink=f"#'{ws.title}'!A1"; c.style='Hyperlink'
    validation=wb.create_sheet('Validation Evidence'); title(validation,'Validation Evidence'); guide.cell(35,1,'Validation Evidence').hyperlink="#'Validation Evidence'!A1"
    dash['A22']='Workbook Guide'; dash['A22'].hyperlink="#'Workbook Guide'!A1"; dash['A22'].style='Hyperlink'
    dash['A23']='Management Actions'; dash['A23'].hyperlink="#'Management Actions'!A1"; dash['A23'].style='Hyperlink'
    wb.properties.creator='Cheki Wangchuk'; wb.properties.title='CHENQO Executive Business Intelligence Report'
    check('25 worksheets',len(wb.worksheets)==25)
    if any(c['status']=='FAIL' for c in checks): raise RuntimeError('Source readiness failed')
    wb.save(STAGED)
    test=load_workbook(STAGED)
    for name,(headers,rows) in expected.items():
        ws=test[name]; check(name+' round-trip values',all(ws.cell(5,j).value==h for j,h in enumerate(headers,1)) and ws.max_row==len(rows)+5 and all(ws.cell(i,j).value==v or (isinstance(v,float) and isinstance(ws.cell(i,j).value,(int,float)) and math.isclose(v,ws.cell(i,j).value,rel_tol=1e-12,abs_tol=1e-12)) for i,r in enumerate(rows,6) for j,v in enumerate(r,1)))
    check('Native charts',len(test[dash.title]._charts)==2); check('Savings formula',test[dash.title]['B19'].value=='=B14-B15'); test.close()
    for p,h in hashes.items(): check('Source unchanged: '+p.name,digest(p)==h)
    # Include recorded technical controls in workbook; final file is reopened below.
    table_sheet(validation,['Control','Status'],[[c['control'],c['status']] for c in checks],'ValidationControls')
    wb.save(STAGED); final=load_workbook(STAGED); check('Final workbook readable',len(final.worksheets)==25); final.close()

try:
    main()
except Exception as exc:
    check(f'Execution: {type(exc).__name__}: {exc}',False)
success=bool(checks) and all(c['status']=='PASS' for c in checks) and STAGED.is_file()
with (ARCHIVE/'excel_validation.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['control','status']); w.writeheader(); w.writerows(checks)
if success: shutil.copy2(STAGED,OUTPUT)
summary={'stage':'09F.7','excel_published':success,'controls_assessed':len(checks),'controls_passed':sum(c['status']=='PASS' for c in checks),'controls_failed':sum(c['status']=='FAIL' for c in checks),'technical_validation_passed':success,'manual_visual_review_completed':False,'formula_recalculation_verified':False,'archive':str(ARCHIVE),'sha256':digest(OUTPUT) if success else None}
(ARCHIVE/'excel_report_summary.json').write_text(json.dumps(summary,indent=4),encoding='utf-8')
if success:
    for n in ('excel_report_summary.json','excel_validation.csv'): shutil.copy2(ARCHIVE/n,EVIDENCE/n)
print(json.dumps(summary,indent=4)); raise SystemExit(0 if success else 1)
