import pathlib
p = pathlib.Path("index.js")
t = p.read_text()
old = "const videoURL = `${APINAUFRA}/instagram?apikey=${NAUFRA_KEY}&url=${encodeURIComponent(q.trim())}`;"
lines = [
  "let videoURL = '';",
  "try {",
  "  const r1 = await axios.get('https://api.vreden.my.id/api/igdownload?url=' + encodeURIComponent(q.trim()));",
  "  const res = r1.data?.result;",
  "  if (Array.isArray(res) && res[0]?.url) videoURL = res[0].url;",
  "  else if (res?.url) videoURL = res.url;",
  "} catch(e) {}",
  "if (!videoURL) {",
  "  const r2 = await axios.get('https://api.siputzx.my.id/api/d/igdl?url=' + encodeURIComponent(q.trim()));",
  "  const d2 = r2.data?.data;",
  "  if (Array.isArray(d2) && d2[0]?.url) videoURL = d2[0].url;",
  "  else if (d2?.url) videoURL = d2.url;",
  "}",
  "if (!videoURL) throw new Error('IG sin video');",
]
new = "\n    ".join(lines)
if old in t:
    t = t.replace(old, new, 1)
    p.write_text(t)
    print("PARCHE IG OK")
else:
    print("No encontre la linea")
