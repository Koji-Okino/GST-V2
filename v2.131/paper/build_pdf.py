"""Offline English PDF from the Pandoc AST, ReportLab and Matplotlib mathtext."""
from pathlib import Path
import argparse,hashlib,json,re,subprocess,tempfile
from html import escape
from PIL import Image as PILImage
import matplotlib
matplotlib.use('Agg')
from matplotlib.mathtext import math_to_image,MathTextParser
from matplotlib.font_manager import FontProperties,findfont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor,black,white
from reportlab.lib.enums import TA_LEFT,TA_CENTER
ROOT=Path(__file__).resolve().parent.parent
W=487.28

def norm(s):
    s=re.sub(r'\\le(?![a-zA-Z])',r'\\leq ',s);s=re.sub(r'\\ge(?![a-zA-Z])',r'\\geq ',s)
    s=s.replace(r'\mathbb Z',r'\mathbb{Z}').replace(r'\mathbb E',r'\mathbb{E}').replace(r'\mathcal W',r'\mathcal{W}').replace(r'\binom mj',r'\binom{m}{j}').replace(r'\mathbf1',r'\mathbf{1}').replace(r'\bmod',r'\operatorname{mod}')
    return re.sub(r'\s+',' ',s).strip()

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--work-dir',type=Path);a=ap.parse_args();work=(a.work_dir or Path(tempfile.mkdtemp(prefix='gst131_pdf_'))).resolve();work.mkdir(parents=True,exist_ok=True)
    source=json.loads(subprocess.check_output(['pandoc','--from=markdown+tex_math_single_backslash+autolink_bare_uris','--to=json',str(ROOT/'PROOF_en.md')],text=True))
    for label,fam,style,weight in [('Serif','DejaVu Serif','normal','normal'),('SerifB','DejaVu Serif','normal','bold'),('SerifI','DejaVu Serif','italic','normal'),('SerifBI','DejaVu Serif','italic','bold'),('Sans','DejaVu Sans','normal','normal'),('SansB','DejaVu Sans','normal','bold'),('Mono','DejaVu Sans Mono','normal','normal')]:
        pdfmetrics.registerFont(TTFont(label,findfont(FontProperties(family=fam,style=style,weight=weight))))
    registerFontFamily('Serif',normal='Serif',bold='SerifB',italic='SerifI',boldItalic='SerifBI');registerFontFamily('Sans',normal='Sans',bold='SansB',italic='Sans',boldItalic='SansB')
    styles={
      'body':ParagraphStyle('body',fontName='Serif',fontSize=9.6,leading=12.7,spaceAfter=6,autoLeading='max',allowWidows=0,allowOrphans=0),
      'small':ParagraphStyle('small',fontName='Serif',fontSize=8.7,leading=11.7,spaceAfter=8,autoLeading='max'),
      'h1':ParagraphStyle('h1',fontName='Sans',fontSize=10.5,leading=14,spaceAfter=8,textColor=HexColor('#444444'),keepWithNext=True),
      'title':ParagraphStyle('title',fontName='SansB',fontSize=17,leading=21,spaceAfter=12,keepWithNext=True),
      'h2':ParagraphStyle('h2',fontName='SansB',fontSize=11.4,leading=15,spaceBefore=10,spaceAfter=6,keepWithNext=True),
      'h3':ParagraphStyle('h3',fontName='SerifB',fontSize=10.2,leading=13,spaceBefore=7,spaceAfter=5,keepWithNext=True),
      'cell':ParagraphStyle('cell',fontName='Serif',fontSize=8.6,leading=11.5,autoLeading='max'),
      'code':ParagraphStyle('code',fontName='Mono',fontSize=8.2,leading=11,spaceAfter=8,backColor=HexColor('#f2f3f5'))}
    cache={};parser=MathTextParser('path')
    def math(s,size=9.6):
        key=(norm(s),size)
        if key in cache:return cache[key]
        prop=FontProperties(size=size,math_fontfamily='dejavuserif')
        parsed=parser.parse('$'+key[0]+'$',dpi=72,prop=prop)
        path=work/(hashlib.sha256((key[0]+str(size)).encode()).hexdigest()+'.png')
        math_to_image('$'+key[0]+'$',str(path),prop=prop,dpi=360,format='png',color='black')
        with PILImage.open(path) as im:w,h=im.size
        cache[key]=(path,w/5,h/5,parsed.depth);return cache[key]
    def inline(seq,size=9.6):
        out=[]
        for n in seq:
            t=n['t'];c=n.get('c')
            if t=='Str':out.append(escape(c))
            elif t in ('Space','SoftBreak'):out.append(' ')
            elif t=='LineBreak':out.append('<br/>')
            elif t in ('Strong','Emph','SmallCaps'):
                tag={'Strong':'b','Emph':'i','SmallCaps':'span'}[t];out.append('<'+tag+'>'+inline(c,size)+'</'+tag+'>')
            elif t=='Code':out.append('<font name="Mono">'+escape(c[1])+'</font>')
            elif t=='Math':
                p,w,h,d=math(c[1],size);out.append(f'<img src="{p}" width="{w}" height="{h}" valign="{-d}"/>')
            elif t=='Link':out.append('<a href="'+escape(c[2][0],quote=True)+'">'+inline(c[1],size)+'</a>')
            elif t=='Quoted':out.append('“'+inline(c[1],size)+'”')
            else:raise ValueError(('inline',t,c))
        return ''.join(out)
    def display(raw):
        if r'\begin{cases}' in raw:
            lines=[r'U_1/G=\max(b_0,b_1)e_0,',r'U_2/G=b_0e_0+b_1e_1-IJ\quad(k=1),',r'U_2/G=b_0E\quad(k=2,3),\qquad U_2/G=Be_0\quad(k\ge4),',r'U_3/G=BE-(\min(b_0,b_1)-I)(e_1-J),\qquad U_4=GBE.']
        else:
            raw=re.sub(r'\\(?:begin|end)\{(?:aligned|split)\}','',raw)
            lines=[s.replace(',&',r',\quad ').replace('&','').strip() for s in raw.split(r'\\') if s.strip()]
        out=[Spacer(1,3)]
        for s in lines:
            p,w,h,d=math(s,10.2)
            scale=min(1,W/w);im=Image(str(p),width=w*scale,height=h*scale);im.hAlign='CENTER';out.extend([im,Spacer(1,4)])
        out.append(Spacer(1,3));return KeepTogether(out)
    story=[];head2=0;tablecount=0
    for b in source['blocks']:
        t=b['t'];c=b.get('c')
        if t=='Header':
            level,attr,seq=c;txt=''.join(n.get('c','') for n in seq if n['t']=='Str')
            if level==2:head2+=1
            style='h1' if level==1 else 'title' if level==2 and head2==1 else 'h2' if level==2 else 'h3'
            if txt=='References':story.append(Spacer(1,8))
            par=Paragraph(inline(seq,styles[style].fontSize),styles[style]);par.bookmark=(attr[0],re.sub('<[^>]+>','',inline(seq,styles[style].fontSize)),0 if level<=2 else 1);story.append(par)
        elif t in ('Para','Plain'):
            pending=[]
            for node in c:
                if node['t']=='Math' and node['c'][0]['t']=='DisplayMath':
                    if pending:story.append(Paragraph(inline(pending),styles['body']));pending=[]
                    story.append(display(node['c'][1]))
                else:pending.append(node)
            if pending:story.append(Paragraph(inline(pending),styles['body']))
        elif t=='Table':
            tablecount+=1;rows=c[3][1][:]
            for body in c[4]:rows.extend(body[2]);rows.extend(body[3])
            rows.extend(c[5][1]);data=[]
            for row in rows:
                data.append([Paragraph('<br/>'.join(inline(bl['c'],8.6) for bl in cell[4]),styles['cell']) for cell in row[1]])
            cols=len(data[0]);widths=([75,W-75] if tablecount==1 else [75,W-75] if tablecount==2 else [60,285,W-345] if tablecount==3 else [120]+[(W-120)/(cols-1)]*(cols-1) if tablecount in (4,5,6,7) else [48,92,245,W-385] if tablecount==8 else [W-60,60])
            table=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),('LINEABOVE',(0,0),(-1,0),.6,black),('LINEBELOW',(0,0),(-1,0),.5,black),('LINEBELOW',(0,-1),(-1,-1),.6,black),('BACKGROUND',(0,0),(-1,0),HexColor('#f1f3f5'))]))
            story.extend([Spacer(1,4),table,Spacer(1,8)])
        elif t=='CodeBlock':story.append(KeepTogether([Paragraph(escape(c[1]).replace('\n','<br/>'),styles['code'])]))
        elif t=='OrderedList':
            for i,item in enumerate(c[1],c[0][0]):
                for bl in item:story.append(Paragraph(str(i)+'. '+inline(bl['c'],8.7),styles['small']))
        else:raise ValueError(('block',t))
    class Doc(SimpleDocTemplate):
        def afterFlowable(self,f):
            if hasattr(f,'bookmark'):
                key,title,level=f.bookmark;self.canv.bookmarkPage(key);self.canv.addOutlineEntry(title,key,level,False)
    def page(canv,doc):
        canv.setFont('Sans',7.4);canv.setFillColor(HexColor('#444444'));canv.drawString(54,817,'GST v2.131');canv.drawRightString(541.28,817,'Koji Okino · SD Lab LLC');canv.setStrokeColor(HexColor('#aaaaaa'));canv.line(54,810,541.28,810);canv.setFont('Serif',8);canv.drawCentredString(297.64,27,str(doc.page))
    doc=Doc(str(ROOT/'GST_v2.131_EN.pdf'),pagesize=(595.28,841.89),rightMargin=54,leftMargin=54,topMargin=43,bottomMargin=43,title='Generative Structural Theory v2.131',author='Koji Okino',subject='DOI 10.5281/zenodo.24938380')
    doc.build(story,onFirstPage=page,onLaterPages=page)
    print('PASS offline PDF build:',len(cache),'rendered math fragments;',tablecount,'tables')
if __name__=='__main__':main()
