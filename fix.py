t=open('index.js').read()
bloque="default:\n  if (text.startswith('/') or text.startswith('!'))"
# buscamos el bloque que pusimos y lo borramos por partes
import re
patron = r"default:\s+if \(text\.startsWith.*?Comando desconocido.*?\n  \}\n  break;\n"
t2, n = re.subn(patron, "", t, count=1, flags=re.DOTALL)
open('index.js','w').write(t2)
print('BORRADO:', n)
