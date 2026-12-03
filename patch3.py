import pathlib
p = pathlib.Path("index.js")
t = p.read_text()
# Agregar 'code' y 'codebot' a la lista de válidos
if "'code'" not in t.split("_validos")[1].split("];")[0]:
    t = t.replace("'serbot',", "'serbot', 'code', 'codebot',", 1)
p.write_text(t)
print("PARCHE 3 OK")
