# 精灵转运战记 0.76.305 下载脚本：python3 download.py [版本下载地址]
# 默认从 GitHub 版本 v0.76.305 下载 manifest.json 和 3 个分卷，逐卷校验大小和 SHA256，拼成 elf-076305.zip 后再校验整包。
import sys,json,hashlib,urllib.request,pathlib
url=(sys.argv[1] if len(sys.argv)>1 else 'https://github.com/wuxian1016/elf-fortune-handoff/releases/download/v0.76.305').rstrip('/')+'/'
def get(p):
 with urllib.request.urlopen(url+p,timeout=300) as r:return r.read()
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
