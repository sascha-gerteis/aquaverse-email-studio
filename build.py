import base64,hashlib,io,zipfile,pathlib
root=pathlib.Path(__file__).resolve().parent
raw=base64.b64decode(''.join(p.read_text() for p in sorted((root/'package').glob('*.b64'))),validate=True)
assert hashlib.sha256(raw).hexdigest()=='5ff53aa7a52991137cbcfba5544911bdf1d5944f5ebefaaae99954f454edd0fc'
with zipfile.ZipFile(io.BytesIO(raw)) as z:
 for member in z.infolist():
  p=pathlib.PurePosixPath(member.filename)
  assert not p.is_absolute() and '..' not in p.parts
 z.extractall(root/'app')
print('Verified original V7 archive')

# Apply the annual creative release and run its offline verification.
import runpy
runpy.run_path(str(root/'annual_upgrade.py'),run_name='__main__')
