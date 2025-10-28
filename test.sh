pwd
python3 -m pip --version
python3 -V
ls -lb
python3 - <<'PY'
import sys, pathlib
p = pathlib.Path('.')
print("CWD:", p.resolve())
print("pyproject exists:", (p/'pyproject.toml').exists())
print("Entries:", [x.name for x in p.iterdir()])
PY
export CUDA_VISIBLE_DEVICES=1,3