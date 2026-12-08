from pathlib import Path
from datetime import date
import argparse,re
p=argparse.ArgumentParser();p.add_argument('mode',choices=['normal','navidad','auto']);a=p.parse_args()
mode=a.mode
if mode=='auto':
 today=date.today();mode='navidad' if today.month==12 or (today.month==1 and today.day<7) else 'normal'
readme=Path('README.md');text=readme.read_text(encoding='utf-8')
marker='<!-- modo-perfil: '
if marker not in text: raise SystemExit('Falta marcador de temporada en README.md')
text=re.sub(r'<!-- modo-perfil: (?:normal|navidad) -->',f'<!-- modo-perfil: {mode} -->',text)
for asset in ('hero','terminal','divider','footer'):
 ext='gif' if asset in ('hero','terminal','divider') else 'svg'
 text=re.sub(rf'assets/seasonal/{asset}-(?:normal|navidad)\.(?:svg|gif)',f'assets/seasonal/{asset}-{mode}.{ext}',text)
readme.write_text(text,encoding='utf-8')
print('Modo aplicado:',mode)
