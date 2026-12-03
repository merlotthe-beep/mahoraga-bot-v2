const { execFile } = require('child_process');
const fs = require('fs');
function run(args){ return new Promise((res,rej)=> execFile('yt-dlp', args, (e,stdout,stderr)=> e?rej(new Error(stderr||e.message)):res(stdout))); }
async function playFree(Naufra, from, q, info) {
  if (!q) return Naufra.sendMessage(from, { text: '❌ Escribí: /play nombre' }, { quoted: info });
  // 1. Buscar foto + nombre con API rápida (1 seg, sin yt-dlp)
  let d = null;
  try {
    const r = await fetch(`https://yt.lemnoslife.com/search?part=snippet&q=${encodeURIComponent(q)}`, { signal: AbortSignal.timeout(5000) });
    const j = await r.json();
    const v = j.items[0];
    d = { title: v.snippet.title, uploader: v.snippet.channelTitle, thumbnail: v.snippet.thumbnails.high.url, webpage_url: `https://youtu.be/${v.id.videoId}` };
  } catch {
    const json = await run(['--dump-json','--no-playlist','--no-warnings','ytsearch1:'+q]);
    d = JSON.parse(json);
  }
  // 2. FOTO + NOMBRE AL INSTANTE
  await Naufra.sendMessage(from, { image: { url: d.thumbnail }, caption: `🎵 *${d.title}*\n👤 ${d.uploader||''}` }, { quoted: info });
  // 3. Audio que tarde lo que tenga que tardar
  const base = `play_${Date.now()}`;
  let file = null;
  for (const f of ['251/bestaudio[ext=webm]/bestaudio','140/bestaudio']) {
    try {
      await run(['-f', f, '--no-playlist','--no-warnings','-o', base + '.%(ext)s', d.webpage_url]);
      file = fs.readdirSync('.').find(x=>x.startsWith(base+'.'));
      if (file) break;
    } catch {}
  }
  await Naufra.sendMessage(from, { audio: fs.readFileSync(file), mimetype: 'audio/mpeg', fileName: d.title + '.mp3' }, { quoted: info });
  try { fs.unlinkSync(file); } catch {}
}
module.exports = { playFree };
