const { makeWASocket, useMultiFileAuthState, DisconnectReason } = require('@whiskeysockets/baileys');
const fs = require('fs');
const pino = require('pino');

async function startSerbot(numero, sockPrincipal, chatId) {
  numero = numero.replace(/[^0-9]/g, '');
  if (!numero) {
    await sockPrincipal.sendMessage(chatId, { text: '❌ Uso: .code 595981234567' });
    return;
  }
  const carpeta = './serbot-sessions/' + numero;
  if (!fs.existsSync(carpeta)) fs.mkdirSync(carpeta, { recursive: true });
  const { state, saveCreds } = await useMultiFileAuthState(carpeta);
  const sock = makeWASocket({
    auth: state,
    printQRInTerminal: false,
    logger: pino({ level: 'silent' }),
    browser: ['Ubuntu', 'Chrome', '120.0.0'],
  });
  sock.ev.on('creds.update', saveCreds);
  if (!sock.authState.creds.registered) {
    await new Promise(r => setTimeout(r, 2000));
    try {
      const code = await sock.requestPairingCode(numero);
      await sockPrincipal.sendMessage(chatId, { text: `✅ *SERBOT MAHORAGA*\n\nTu código es:\n\n*${code}*\n\n1. Abrí WhatsApp en el otro celu\n2. Ajustes > Dispositivos vinculados > Vincular dispositivo\n3. Poné "Vincular con número" y pegá el código\n\nTenés 1 minuto.` });
    } catch(e) {
      await sockPrincipal.sendMessage(chatId, { text: '❌ No se pudo generar el código. Intentá de nuevo en 1 min. Error: ' + e.message });
    }
  } else {
    await sockPrincipal.sendMessage(chatId, { text: '✅ Ese número ya está vinculado como serbot.' });
  }
  sock.ev.on('connection.update', async (u) => {
    if (u.connection === 'open') {
      await sockPrincipal.sendMessage(chatId, { text: '🎉 Serbot conectado: ' + numero });
      // Acá el sub-bot ya está conectado. Por ahora responde ping/menu básico
      sock.ev.on('messages.upsert', async ({ messages }) => {
        const m = messages[0];
        if (!m.message || m.key.fromMe) return;
        const texto = m.message.conversation || m.message.extendedTextMessage?.text || '';
        if (texto.toLowerCase() === '.ping') {
          await sock.sendMessage(m.key.remoteJid, { text: '🏓 Pong! Soy tu serbot Mahoraga' });
        }
        if (texto.toLowerCase() === '.menu') {
          await sock.sendMessage(m.key.remoteJid, { text: '🤖 Soy serbot de Mahoraga\nComandos activos: .ping / .menu\nEl resto de comandos se agregan después.' });
        }
      });
    }
    if (u.connection === 'close' && u.lastDisconnect?.error?.output?.statusCode !== DisconnectReason.loggedOut) {
      startSerbot(numero, sockPrincipal, chatId);
    }
  });
}

module.exports = { startSerbot };
