import re,sys
src=open(sys.argv[1],encoding='utf-8').read(); N=sys.argv[2]
m=re.search(r'^<template data-screen',src,re.M); cut=m.start()   # first real template, after the doc comment
head,body=src[:cut],src[cut:]
cases={
 "missing-screen": head+body.replace('data-action="navigate:','data-action="navigate:no-such-screen-',1),
 "unknown-action": head+re.sub(r'data-action="[^"]+"','data-action="explode:now"',body,count=1),
 "missing-modal": head+body.replace('</template>','<button data-action="modal:ghost">x</button></template>',1),
 "unfilled-placeholder": src.replace('<title>','<title>__TITLE__ ',1),
}
for k,v in cases.items():
    open(f"{N}/{k}.html","w",encoding='utf-8').write(v); print(f"injected {k} at char {cut}+ ")
