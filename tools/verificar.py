from pathlib import Path
import re
from html.parser import HTMLParser

root = Path(__file__).resolve().parents[1]
class Reader(HTMLParser):
    def __init__(self):
        super().__init__(); self.chapters=[]; self.missing=[]; self.images=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='section' and 'chapter' in a.get('class','').split(): self.chapters.append(a.get('id'))
        if tag=='img':
            self.images+=1; src=a.get('src','')
            if src and not src.startswith(('data:','http:','https:')) and not (root/src).is_file(): self.missing.append(src)
p=Reader(); p.feed((root/'index.html').read_text(encoding='utf-8'))
assert p.chapters==[f'c{i}' for i in range(11)], p.chapters
assert not p.missing,p.missing
assert p.images>=49,p.images
print(f'OK: {len(p.chapters)} capítulos, {p.images} tags img, nenhum recurso local de imagem ausente.')
