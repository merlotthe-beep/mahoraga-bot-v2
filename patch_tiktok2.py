import pathlib
p = pathlib.Path("index.js")
t = p.read_text()

# Borramos el parche anterior si quedó a medias
t = t.replace('    // Fallback sin key: TikWM libre', '    // TikWM libre - sin key')
# Buscamos la línea de videoURL de tiktok y la reemplazamos por TikWM directo
old = "    const videoURL = `${APINAUFRA}/tiktok?apikey=${NAUFRA_KEY}&url=${encodeURIComponent(q.trim())}`"
new = """    // TikTok 100% libre, sin NauFra
    let videoURL = "";
    try {
      const r = await axios.get(`https://www.tikwm.com/api/?url=${encodeURIComponent(q.trim())}`);
      const d = r.data?.data;
      videoURL = d?.play || d?.wmplay || d?.hdplay;
      if (d?.title) q = d.title;
      if (!videoURL) throw new Error("TikWM sin video");
    } catch (e2) {
      console.log("TikWM falló:", e2.message);
      throw e2;
    }"""

if old in t:
    t = t.replace(old, new)
    print("PARCHE TIKTOK V2 OK - ahora usa solo TikWM")
else:
    print("NO ENCONTRÉ la línea vieja. ¿Ya la habías parchado antes?")
    # Intentamos buscar cualquier videoURL de tiktok que haya quedado
    import re
    print(re.findall(r".{0,40}tiktok.{0,80}", t)[:3])

p.write_text(t)
print("LISTO")
