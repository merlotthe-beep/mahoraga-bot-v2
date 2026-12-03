import pathlib
p = pathlib.Path("index.js")
t = p.read_text()

old = """    const videoURL = `${APINAUFRA}/tiktok?apikey=${NAUFRA_KEY}&url=${encodeURIComponent(q.trim())}`"""

new = """    let videoURL = `${APINAUFRA}/tiktok?apikey=${NAUFRA_KEY}&url=${encodeURIComponent(q.trim())}`
    // Fallback sin key: TikWM libre
    try {
      const test = await axios.get(videoURL, { timeout: 8000 });
      if (!test.data) throw new Error("sin datos");
    } catch (e) {
      console.log("NauFra TikTok falló, usando TikWM libre");
      const r = await axios.get(`https://www.tikwm.com/api/?url=${encodeURIComponent(q.trim())}`);
      const d = r.data?.data;
      videoURL = d?.play || d?.wmplay || d?.hdplay;
      if (!videoURL) throw new Error("TikWM sin video");
      q = d?.title || q;
    }"""

if old in t:
    t = t.replace(old, new)
    p.write_text(t)
    print("PARCHE TIKTOK OK")
else:
    print("NO ENCONTRE EL CODIGO, no se cambió nada")
