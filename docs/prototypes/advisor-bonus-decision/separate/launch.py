from pathlib import Path
import sys
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import study
lines=(here/'host.md').read_text().splitlines()
question=lines[2][1:-1]
def launch(case):
    key,weight,short=case
    q=question.replace('结算单上这车一共该付多少？','') if short else question
    fs={lines[4]:lines[5][2:],lines[7]:lines[8][2:].replace('【甲：六十／乙：二十】',weight)}
    study.pair(study.D/"separate",key,[q],fs)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(launch,[('fullFirst','六十',False),('fullSecond','二十',False),('shortFirst','六十',True),('shortSecond','二十',True)]))
