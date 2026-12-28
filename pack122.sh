set -e
node_modules/.bin/esbuild branches.js --bundle --minify --outfile=branches.bundle
python - <<'PY'
from pathlib import Path
d=Path('.')
html=Path('branches.template').read_text().replace('DATA22',(d/'parts122.json').read_text()).replace('JS22','/*'+Path('node_modules/three/LICENSE').read_text()+'*/\n'+(d/'branches.bundle').read_text())
Path('branches.html').write_text(html)
PY
