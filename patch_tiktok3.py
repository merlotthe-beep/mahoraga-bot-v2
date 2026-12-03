import pathlib, re
p = pathlib.Path("index.js")
t = p.read_text()

# Reemplazamos todo el bloque desde let videoURL de tiktok hasta el cierre del fallback
pattern = r"    let videoURL = `\$\{APINAUFRA\}/tiktok.*?    \};"
new_block = """    let videoURL = "";
    const r = await axios.get(`https://www.tikwm.com/api/?url=${encodeURIComponent(q.trim())}`);
    const d = r.data?.data;
    videoURL = d?.play || d?.wmplay || d?.hdplay;
    if (d?.title) q = d.title;
    if (!videoURL) throw new Error("TikWM sin video");"""

t2, n = re.subn(pattern, new_block, t, count=1, flags=re.DOTALL)
print(f"Reemplazos: {n}")
if n==1:
    print("PARCHE TIKTOK V3 OK - ya no usa NauFra")
    p.write_text(t2)
else:
    print("No encontré el bloque, no cambié nada")
