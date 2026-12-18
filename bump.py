# run before each push: stamps a new build id into index.html and version.json
import re,time,json,pathlib
v=time.strftime('%Y%m%d%H%M%S')
p=pathlib.Path(__file__).with_name('index.html');t=p.read_text(encoding='utf8')
t=re.sub(r'const BUILD="[^"]*";',f'const BUILD="{v}";',t,count=1);p.write_text(t,encoding='utf8')
p.with_name('version.json').write_text(json.dumps({"v":v})+"\n")
print(v)
