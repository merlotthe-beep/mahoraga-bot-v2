import re
t=open('index.js').read()
if 'Comando desconocido' in t:
    print('YA ESTABA, NO SE DUPLICA')
else:
    # sacar todos los case del switch principal (entre switch(comando) y el default de sin prefijo)
    inicio = t.find('switch(comando)')
    fin = t.find('COMANDOS SIN PREFIJO', inicio)
    bloque = t[inicio:fin]
    casos = sorted(set(re.findall(r"case\s+['\"]([^'\"]+)['\"]\s*:", bloque)))
    lista = ", ".join(f"'{c}'" for c in casos)
    codigo = f"""
// === COMANDO DESCONOCIDO (auto) ===
const _validos = [{lista}];
if (isCmd && !_validos.includes(comando)) {{
  await enviar('❓ Comando desconocido. Usa /menu para ver los comandos disponibles.');
  return;
}}
"""
    t = t.replace('switch(comando) {', codigo + '\nswitch(comando) {', 1)
    open('index.js','w').write(t)
    print('LISTO, SE AGREGARON', len(casos), 'COMANDOS VALIDOS')
