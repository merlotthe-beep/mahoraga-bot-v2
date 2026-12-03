import pathlib
p = pathlib.Path("index.js")
t = p.read_text()
# 1. Agregar el require arriba, después del primer require
if "serbot.js" not in t:
    t = t.replace("require(", "const { startSerbot } = require('./serbot.js');\nrequire(", 1)
# 2. Agregar el case 'code' antes del case 'infobot'
codigo = """case 'code': case 'serbot': case 'codebot': {
  const numero = (typeof args !== 'undefined' ? args.join(' ') : '') || (typeof q !== 'undefined' ? q : '') || '';
  await startSerbot(numero, Naufra, from);
  break;
}

case 'infobot':"""
if "case 'code'" not in t:
    t = t.replace("case 'infobot':", codigo, 1)
p.write_text(t)
print("PARCHADO OK")
