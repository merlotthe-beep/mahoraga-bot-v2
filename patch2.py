import pathlib
p = pathlib.Path("index.js")
t = p.read_text()
# Poner el require en una línea nueva al principio, sin tocar la línea 1
if "startSerbot" not in t:
    t = "const { startSerbot } = require('./serbot.js');\n" + t
# Agregar case 'code' antes de case 'infobot'
codigo = """case 'code': case 'serbot': case 'codebot': {
  const numero = (typeof args !== 'undefined' ? args.join(' ') : '') || (typeof q !== 'undefined' ? q : '') || '';
  await startSerbot(numero, Naufra, from);
  break;
}

case 'infobot':"""
if "case 'code'" not in t:
    t = t.replace("case 'infobot':", codigo, 1)
p.write_text(t)
print("PARCHADO OK V2")
