const {execSync} = require('child_process');
try {
  const out = execSync(`yt-dlp --remote-components ejs:github --js-runtimes node:deno --get-id --get-title --get-duration "ytsearch1:feliz cumpleaños"`, {encoding:"utf8", timeout:90000}).trim().split("\n");
  console.log("OUT:", out);
  console.log("ID:", out[0]);
} catch(e) {
  console.log("ERROR:", e.message);
  console.log("STDOUT:", e.stdout?.toString().slice(0,500));
  console.log("STDERR:", e.stderr?.toString().slice(0,500));
}
