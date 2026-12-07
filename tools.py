from pathlib import Path
from uuid import uuid4
from openpyxl import Workbook
from docx import Document
from pptx import Presentation
from pptx.util import Inches, Pt

DATA = {'shopify': 'Illustrative profile: commerce software platform.', 'acme': 'Fictional mid-sized retailer.'}

def research(company: str) -> dict:
    return {'company': company, 'profile': DATA.get(company.lower(), 'No verified profile available.'), 'source': 'Local demonstration dataset; not live research'}

def roi(employees: int, hours_saved_weekly: float, hourly_cost: float, annual_cost: float) -> dict:
    if employees <= 0 or min(hours_saved_weekly, hourly_cost) < 0 or annual_cost <= 0 or hours_saved_weekly > 168:
        raise ValueError('Invalid ROI assumptions')
    savings = employees * hours_saved_weekly * hourly_cost * 52
    return {'employees': employees, 'hours_saved_weekly': hours_saved_weekly, 'hourly_cost': hourly_cost, 'annual_cost': annual_cost, 'annual_savings': savings, 'net_savings': savings-annual_cost, 'roi_percent': (savings-annual_cost)/annual_cost*100, 'payback_months': annual_cost/savings*12 if savings else None}

def generate(company: str, profile: str, employees: int, hours_saved_weekly: float, hourly_cost: float, annual_cost: float) -> list[str]:
    r = roi(employees, hours_saved_weekly, hourly_cost, annual_cost)
    folder = Path('outputs') / uuid4().hex
    folder.mkdir(parents=True)
    lines = [f'Company: {company}', f'Profile: {profile}', 'Illustrative estimates, not verified forecasts.', f'Assumptions: {employees} employees; {hours_saved_weekly} hours/week each; ${hourly_cost}/hour; ${annual_cost:,.2f} annual cost.', f'Annual savings: ${r["annual_savings"]:,.2f}', f'Net annual savings: ${r["net_savings"]:,.2f}', f'ROI: {r["roi_percent"]:.1f}%']
    wb = Workbook(); ws = wb.active; ws.title = 'ROI Model'
    for row in [('Metric','Value'),('Employees',employees),('Hours saved per week',hours_saved_weekly),('Hourly cost',hourly_cost),('Annual solution cost',annual_cost),('Annual savings','=B2*B3*B4*52'),('Net savings','=B6-B5'),('ROI','=B7/B5'),('Simple payback months','=IF(B6>0,B5/B6*12,"N/A")')]: ws.append(row)
    ws['B8'].number_format='0.0%'; ws.column_dimensions['A'].width=32; ws.column_dimensions['B'].width=20
    wb.save(folder/'roi.xlsx')
    doc=Document(); doc.add_heading('SalesPilot | Business proposal',0)
    for line in lines: doc.add_paragraph(line)
    doc.add_heading('Recommended next step',1); doc.add_paragraph('Validate assumptions with the prospect before making a commercial commitment.'); doc.save(folder/'proposal.docx')
    prs=Presentation(); slide=prs.slides.add_slide(prs.slide_layouts[0]); slide.shapes.title.text=company; slide.placeholders[1].text='Sales opportunity | Illustrative analysis'
    for title, content in [('Company overview',lines[1:3]),('Value model',lines[3:]),('Next steps',['Validate assumptions with the prospect.','Agree on a pilot and measurable success criteria.'])]:
        slide=prs.slides.add_slide(prs.slide_layouts[1]); slide.shapes.title.text=title; tf=slide.placeholders[1].text_frame; tf.clear()
        for i,line in enumerate(content):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text=line; p.font.size=Pt(22)
    prs.save(folder/'sales_deck.pptx')
    return [str(folder/n) for n in ('roi.xlsx','proposal.docx','sales_deck.pptx')]
