// Hats of the Fallen als gewoon programma: één venster met het spel erin, zonder internet
const { app, BrowserWindow } = require('electron'), path = require('path')
if (!app.requestSingleInstanceLock()) app.quit()
else {
  let w
  app.on('second-instance', () => { if (w) { if (w.isMinimized()) w.restore(); w.focus() } })
  app.whenReady().then(() => {
    w = new BrowserWindow({ width: 1280, height: 720, useContentSize: true, minWidth: 960, minHeight: 540, backgroundColor: '#160a1c', autoHideMenuBar: true, title: 'Hats of the Fallen', show: false, webPreferences: { contextIsolation: true, sandbox: true, nodeIntegration: false, spellcheck: false } })
    w.removeMenu(); w.once('ready-to-show', () => { w.maximize(); w.show() })
    w.webContents.setWindowOpenHandler(() => ({ action: 'deny' })); w.webContents.on('will-navigate', e => e.preventDefault())
    w.webContents.on('before-input-event', (e, k) => { if (k.type === 'keyDown' && (k.key === 'F11' || (k.key === 'Enter' && k.alt))) { w.setFullScreen(!w.isFullScreen()); e.preventDefault() } })
    w.loadFile(path.join(__dirname, 'spel.html'))
  })
  app.on('window-all-closed', () => app.quit())
}
