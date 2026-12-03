# Jana public/index.html daripada src/body.html (src/body.html juga dipakai untuk preview).
b=open('src/body.html').read()
i=b.index('<style>'); head=b[:i]; rest=b[i:]; j=rest.index('</style>')+8
og='<meta property="og:title" content="Tone Lab Guitars, Setapak KL">\n<meta property="og:description" content="Setup gitar dari RM60 dan kelas gitar RM70 sesi 2 jam. WhatsApp 019-679 5884.">\n<meta property="og:image" content="assets/kelas-poster.jpg">\n'
html='<!doctype html>\n<html lang="ms">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'+head.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')+og+rest[:j]+'\n</head>\n<body>\n'+rest[j:]+'\n</body>\n</html>\n'
open('public/index.html','w').write(html)
