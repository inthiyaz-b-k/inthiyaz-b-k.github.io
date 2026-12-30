"""Generate inline SVG illustrations and a matching editable diagrams.net workbook."""
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
import re
book=ET.Element('mxfile',host='app.diagrams.net')
blue='#205fcc'; green='#078579'; ink='#263c5a'; orange='#d76529'; pale='#e2edff'; sea='#d0f5eb'; gray='#93aac7'
def start(title):
 global root,svg
 root=ET.SubElement(ET.SubElement(ET.SubElement(book,'diagram',name=title),'mxGraphModel',pageWidth='520',pageHeight='220',grid='0'),'root')
 ET.SubElement(root,'mxCell',id='0');ET.SubElement(root,'mxCell',id='1',parent='0')
 svg=[]
def shape(x,y,w,h,fill,stroke='none',label='',color=ink,r=5,oval=False):
 style=f'fillColor={fill};strokeColor={stroke};strokeWidth=1.5;fontColor={color};fontSize=14;align=center;verticalAlign=middle;'
 style+= 'ellipse;' if oval else f'rounded=1;absoluteArcSize=1;arcSize={2*r};'
 cell=ET.SubElement(root,'mxCell',id=str(len(root)),parent='1',vertex='1',style=style,value=label)
 ET.SubElement(cell,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),**{'as':'geometry'})
 tag=f'ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}"' if oval else f'rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"'
 svg.append(f'<{tag} fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
 if label:svg.append(f'<text x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle" fill="{color}">{escape(label)}</text>')
def line(x,y,u,v,color=gray,arrow=False,width=2):
 cell=ET.SubElement(root,'mxCell',id=str(len(root)),parent='1',edge='1',style=f'strokeColor={color};strokeWidth={width};endArrow={"classic" if arrow else "none"};')
 g=ET.SubElement(cell,'mxGeometry',relative='1',**{'as':'geometry'})
 for a,b,t in [(x,y,'sourcePoint'),(u,v,'targetPoint')]:ET.SubElement(g,'mxPoint',x=str(a),y=str(b),**{'as':t})
 marker=' marker-end="url(#tip)"' if arrow else ''
 svg.append(f'<path d="M{x} {y}L{u} {v}" stroke="{color}" stroke-width="{width}"{marker}/>')
def text(x,y,s,col=ink):shape(x-80,y-12,160,24,'none','none',s,col)
def dot(x,y,col,r=5):shape(x-r,y-r,2*r,2*r,col,oval=True)
def box(x,y,s,on=True):shape(x,y,118,40,sea if on else pale,green if on else blue,s,green if on else blue,8)
def car(x,y):
 shape(x,y,36,60,ink,'none',r=9);shape(x+4,y+10,28,14,'#acd5ff');shape(x+5,y+40,26,9,'#acd5ff')
 for a in [4,24]:shape(x+a,y+54,8,3,'#ff925d')
def render(i,k):
 if i==0:
  line(136,110,178,110,gray,True)
  for j,y in enumerate([49,171]):
   active=k==0 or k==j+1
   line(312,110,382,y,green if active else '#ced9ea',True)
   box(382,y-20,['Path','Freespace'][j],active)
  box(18,90,'Sensor input',False)
  for d in [16,8,0]:shape(194-d,65+d,118,76,pale,blue,'Backbone' if not d else '',blue)
  text(244,184,'Shared features',blue)
 elif i==1:
  for a in range(12):
   for b in range(6):
    x=132+a*22;y=33+b*22
    truth=2<=a<=8 and b>=1
    pred=2+k<=a<=8+k and b>=1
    shape(x,y,19,19,green if truth and pred else orange if pred else blue if truth else '#e2eaf4',r=3)
  text(68,99,'IoU');text(68,122,f'{(7-k)/(7+k):.2f}',green)
  for x,s,col in [(130,'Label only',blue),(253,'Overlap',green),(401,'Prediction only',orange)]:text(x,192,s,col)
 elif i==2:
  clusters=[(121,80,'Night'),(325,52,'Rain'),(382,145,'Traffic')]
  for j,(x,y,s) in enumerate(clusters):
   for a,b in [(-28,4),(-9,14),(4,-15),(24,-4),(15,14),(-18,-15)]:dot(x+a,y+b,green if k==j else gray)
   text(x,y+38,s)
  x,y,_=clusters[k];line(216,148,x,y,blue,True);dot(216,148,blue,8);text(216,177,'Query',blue)
  shape(x-42,y-27,84,54,'none',green,r=23)
 elif i==3:
  for x in [58,308]:
   shape(x,22,154,145,'#e4edf8');line(x+76,24,x+76,164,'white',4)
   car(x+60,65)
  shape(109,56,54,78,'none',green)
  shape(359+k*17,56,54,78,'none',orange)
  text(135,189,'Reference',green);text(385,189,['Aligned','Check offset','Review label'][k],orange)
 elif i==4:
  for j,bits in enumerate([32,16,8]):
   y=40+j*63
   text(74,y,['FP32','FP16','INT8'][j],blue if j==k else ink)
   for n in range(bits):shape(121+n*11,y-12,9,24,blue if j==k else '#ceddf2',r=2)
   text(165+bits*11 if bits<32 else 496,y,str(bits))
 elif i==5:
  for j in range(3):
   y=38+j*60;line(132,y,201,98,green if k==0 or j==k-1 else gray,True)
   box(14,y-20,['GitHub','Jira','Confluence'][j],k==0 or j==k-1)
  box(201,78,'Assistant',False);line(319,98,385,98,gray,True);box(385,78,'Report')
  text(248,173,'MCP clients in host',blue)
 else:
  for a in range(5):
   line(68+a*71,95,132+a*71,41,'#cc945c',13)
  for y in [96,149]:shape(52,y,362,14,'#bb7846',r=2)
  for x in [63,208,360]:shape(x,110,43,39,'#936039',r=1)
  if k==0:shape(44,27,402,145,'none',blue)
  else:
   for x in [106,208,251,360]:
    for y in [110,149]:dot(x,y,green,6)
   if k==2:
    for x in [157,305]:line(x,195,x,123,blue,True,4)
  text(245,202,['Pallet extent','Opening corners',''][k],blue)
p=Path('index.html');html=p.read_text()
# Keep project copy separate from the generated markup.
data=[
('Multi-task learning','One model, two driving tasks','At BMW TechWorks India I trained a single network to predict a path and estimate drivable space. Balancing the two tasks’ gradients raised freespace IoU from 0.50 to 0.66, a 32% relative gain, without reducing path accuracy.',
'Both tasks|Path|Freespace','Both outputs reuse the same features, saving a second pass through the backbone.|The path head predicts where the vehicle is likely to travel.|The freespace head marks the area available to drive through. Several paths can fit inside it.'),
('Bird’s-eye-view perception','How much road did we get right?','I built automated ground-truth pipelines from camera and LiDAR data at BMW TechWorks India. In production evaluations, the configurable freespace framework reached 70% mean intersection over union (IoU).',
'Aligned|Shift 1 cell|Shift 2 cells','All 35 labeled cells overlap. IoU divides the intersection by the union.|30 cells overlap out of 40 in either mask. A small shift drops IoU to 0.75.|25 of 45 cells overlap. Both masks still have the same area, but their positions disagree.'),
('Visual retrieval','Finding rare driving scenes','At Bosch I built a CLIP search service that cut scenario discovery from hours to minutes. Engineers could find underrepresented driving conditions in training data.',
'Night|Rain|Traffic','A night query retrieves images with similar visual features.|A different query changes which images rank highest. The dots represent images in a simplified feature space.|Traffic scenes cluster together here. In practice, CLIP compares high-dimensional vectors.'),
('Annotation quality','Which labels need review?','At Bosch I automated quality checks for multi-sensor annotations. The pipeline reduced validation effort by 60% and helped teams release training datasets sooner.',
'Aligned|Small offset|Large offset','Compare the two outlines around the same car. The annotation agrees with the reference.|The car stays fixed while the label shifts. Part of the vehicle now falls outside the box.|The box covers mostly road. A reviewer can investigate the discrepancy before training.'),
('Edge inference','Segmentation at over 60 FPS','At Flux Auto I optimized segmentation models to exceed 60 frames per second on target hardware. I also deployed models on NVIDIA Jetson devices with TensorRT using FP16 and INT8.',
'FP32|FP16|INT8','Each square represents one bit per numeric value. A 32-bit float uses four bytes.|Half precision uses two bytes per value. Actual speed depends on the hardware and operators.|An 8-bit integer uses one byte. Quantization needs a suitable scale and an accuracy check.'),
('Engineering analytics','Engineering reports with MCP','I built an assistant that uses the Model Context Protocol to gather pull requests, issues and documentation updates into one report. Engineers can ask questions in plain language.',
'All|GitHub|Jira|Confluence','The host combines results from multiple tools. Each source has its own access controls.|A pull request lookup shows what changed in code.|Issue status adds context about unresolved work.|Documentation updates can explain decisions behind a change.'),
('Robotic perception','Finding pallet openings','At Flux Auto I used a ResNet backbone to predict keypoints for pallet localization. A robot needs more than the pallet’s overall position to line up with its openings.',
'Detect|Locate|Align','A bounding box shows the pallet’s extent but leaves the openings ambiguous.|Corner points outline the two openings on the front face.|The midpoint of each opening suggests an alignment target. Real manipulation also requires depth and safety checks.')]
out='<h2>Selected work</h2><p>Explore the diagrams using the controls below each figure. The illustrations use synthetic examples. Project results appear in the descriptions.</p><a download href="projects.drawio">Download editable draw.io diagrams ↓</a><svg width="0" height="0" aria-hidden="true"><defs><marker id="tip" markerWidth="6" markerHeight="6" refX="6" refY="3" orient="auto"><path fill="#647d9e" d="M0 0L6 3L0 6Z"/></marker></defs></svg>'
for i,(topic,title,copy,options,notes) in enumerate(data):
 link='<a href="tutorial.html">Explore an example MCP tool call ↗</a>' if i==5 else ''
 out+=f'<article class="study"><div><small>0{i+1} / {topic.upper()}</small><h3>{title}</h3><p>{copy}</p>{link}</div><div class="demo" role="group" aria-label="{topic}">'
 controls=''
 for k,(option,note) in enumerate(zip(options.split('|'),notes.split('|'))):
  start(topic+' - '+option);render(i,k)
  out+=f'<svg role="img" aria-label="{topic} · {option}" viewBox="0 0 520 220" class="frame{" active" if not k else ""}">'+''.join(svg)+'</svg>'
  controls+=f'<button aria-pressed="{str(k==0).lower()}" data-note="{escape(note)}">{option}</button>'
 out+='<div>'+controls+'</div><p aria-live="polite">'+notes.split('|')[0]+'</p></div></article>\n'
bookfile=Path('projects.drawio');ET.ElementTree(book).write(bookfile,encoding='utf-8')
html=re.sub(r'<section id="work">.*?</section>', '<section id="work">'+out+'</section>',html,flags=re.S)
p.write_text(html)
