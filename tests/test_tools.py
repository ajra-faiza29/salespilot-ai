import pytest
from tools import roi, generate, research
from openpyxl import load_workbook
from docx import Document
from pptx import Presentation

def test_roi():
    r=roi(20,3,50,30000); assert r['annual_savings']==156000; assert r['roi_percent']==420

def test_invalid():
    with pytest.raises(ValueError): roi(20,3,50,0)

def test_zero_savings(): assert roi(1,0,50,100)['payback_months'] is None

def test_unknown_company(): assert 'No verified' in research('unknown')['profile']

def test_files(tmp_path,monkeypatch):
    monkeypatch.chdir(tmp_path); x,d,p=generate('Acme','Fictional',20,3,50,30000)
    assert load_workbook(x).active['B8'].value=='=B7/B5'
    assert any('420.0%' in para.text for para in Document(d).paragraphs)
    assert len(Presentation(p).slides)==4
