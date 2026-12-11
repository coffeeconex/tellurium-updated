#!/bin/bash
# usage: render.sh deck.pptx  -> validates, renders r-NN.jpg and grids gridN.jpg (2x2)
P=/root/.claude/skills/synced/cb21473f-aaab-45d9-906c-482be45c69ea_9096fe55-1043-4882-bf25-ecab606a5e77/pptx
python3 $P/scripts/office/validate.py "$1" --original ../sfa_template.pptx 2>&1 | tail -2
python3 $P/scripts/office/soffice.py --headless --convert-to pdf "$1" >/dev/null 2>&1
rm -f r-*.jpg grid*.jpg; pdftoppm -jpeg -r ${2:-70} "${1%.pptx}.pdf" r
python3 - <<'PY'
from PIL import Image
import glob
fs=sorted(glob.glob('r-*.jpg')); ims=[Image.open(f) for f in fs]; w,h=ims[0].size
for k in range(0,len(ims),4):
    g=Image.new('RGB',(w*2,h*2),'white')
    for j,im in enumerate(ims[k:k+4]): g.paste(im,((j%2)*w,(j//2)*h))
    g.save(f'grid{k//4:02d}.jpg')
print(len(ims),'pages')
PY
