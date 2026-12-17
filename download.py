# 精灵转运战记 0.76.306 下载脚本：python3 download.py [版本下载地址]
# 默认从 GitHub 版本 v0.76.306 下载 manifest.json 和 3 个分卷，逐卷校验大小和 SHA256，拼成 elf-076306.zip 后再校验整包。
# 要旧版时把地址换成对应版本，例如 https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.305
# 本机 Python 缺根证书（如 macOS 上 python.org 版）时，自动改用 certifi 或系统自带的 curl 下载。
import sys,json,hashlib,urllib.request,pathlib,ssl,subprocess
url=(sys.argv[1] if len(sys.argv)>1 else 'https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.306').rstrip('/')+'/'
def get(p):
 try:
  with urllib.request.urlopen(url+p,timeout=300) as r:return r.read()
 except Exception as e:
  if 'CERTIFICATE' not in str(e).upper():raise
 try:
  import certifi
  with urllib.request.urlopen(url+p,timeout=300,context=ssl.create_default_context(cafile=certifi.where())) as r:return r.read()
 except ImportError:pass
 return subprocess.run(['curl','-fsSL',url+p],check=True,capture_output=True).stdout
for item in json.loads(get('manifest.json')):
 data=bytearray()
 for name,size,sha in item['parts']:
  print(name)
  part=get(name)
  if len(part)!=size or hashlib.sha256(part).hexdigest()!=sha:raise ValueError(name)
  data.extend(part)
 if hashlib.sha256(data).hexdigest()!=item['sha256']:raise ValueError(item['name'])
 with pathlib.Path(item['name']).open('xb') as f:f.write(data)
 print('OK',item['name'])
