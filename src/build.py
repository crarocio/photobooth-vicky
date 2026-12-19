import base64, json, pathlib
here = pathlib.Path(__file__).parent
mime = {'.jpg': 'image/jpeg', '.webp': 'image/webp', '.png': 'image/png'}
assets = {p.stem: f'data:{mime[p.suffix]};base64,' + base64.b64encode(p.read_bytes()).decode()
          for p in sorted((here / 'assets').iterdir()) if p.suffix in mime}
tpl = (here / 'index.template.html').read_text()
out = tpl.replace('/*ASSETS*/{}', json.dumps(assets)) if '/*ASSETS*/{}' in tpl else tpl
qr = (here / 'qrcode.min.js').read_text().replace('</script', '<\\/script')
out = out.replace('/*QRLIB*/', qr)
(here.parent / 'index.html').write_text(out)
print('ok', len(assets), 'assets', len(out)//1024, 'KB')
