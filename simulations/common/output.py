"""Headless plotting style and portable data/figure exports."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[2]

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.18,'axes.titleweight':'bold','savefig.bbox':'tight','savefig.pad_inches':.18,'svg.hashsalt':'csp-classic-models-v2'})
COLORS=['#c7422c','#247a93','#6c559a','#30816a']
plt.rcParams['axes.prop_cycle']=plt.cycler(color=COLORS)

class Output:
    def __init__(self,directory):
        self.path=directory;self.figure_files=[];self.data_files=[]
        (directory/'figures').mkdir(parents=True,exist_ok=True)
        (directory/'data').mkdir(exist_ok=True)
    def data(self,name,header,rows):
        target=self.path/'data'/f'{name}_metrics.csv'
        with target.open('w',newline='',encoding='utf-8') as handle:
            writer=csv.writer(handle,lineterminator='\n');writer.writerow(header);writer.writerows(rows)
        self.data_files.append(target.relative_to(ROOT).as_posix())
    def figure(self,name,fig):
        for extension in ('png','svg'):
            target=self.path/'figures'/f'{name}.{extension}'
            fig.savefig(target,dpi=165,metadata={'Software':'Condensed-state physics tutorial'} if extension=='png' else {'Date':None,'Creator':'Condensed-state physics tutorial'})
            if extension=='svg':
                # Matplotlib path lines have trailing spaces; normalize for clean Git diffs.
                svg='\n'.join(line.rstrip() for line in target.read_text(encoding='utf-8').splitlines())+'\n'
                target.write_text(svg,encoding='utf-8',newline='\n')
            self.figure_files.append(target.relative_to(ROOT).as_posix())
        plt.close(fig)
