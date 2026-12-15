const vscode = require('vscode');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

function activate(context) {
  const disposable = vscode.commands.registerCommand('entrelinhas.openSceneEditor', async () => {
    const folder = vscode.workspace.workspaceFolders?.[0];
    if (!folder) {
      vscode.window.showErrorMessage('Abra a pasta do projeto Entre Linhas no VS Code primeiro.');
      return;
    }
    const root = folder.uri.fsPath;
    const htmlPath = path.join(root, 'tools', 'scene_editor.html');
    const configPath = path.join(root, 'game', 'data', 'scene_compositions.json');
    if (!fs.existsSync(htmlPath)) {
      vscode.window.showErrorMessage('Não encontrei tools/scene_editor.html neste workspace.');
      return;
    }
    const panel = vscode.window.createWebviewPanel('entrelinhasSceneEditor', 'Editor de cenas · Entre Linhas', vscode.ViewColumn.Active, {
      enableScripts: true,
      retainContextWhenHidden: true,
      localResourceRoots: [vscode.Uri.file(path.join(root, 'game'))]
    });
    const nonce = crypto.randomBytes(16).toString('base64');
    panel.webview.html = fs.readFileSync(htmlPath, 'utf8')
      .replace('<head>', `<head><meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src ${panel.webview.cspSource} data:; style-src 'unsafe-inline'; script-src 'nonce-${nonce}';">`)
      .replace('__NONCE__', nonce);

    panel.webview.onDidReceiveMessage(async message => {
      if (message.type === 'ready') {
        let data = { schema_version: 1, scenes: {} };
        try { data = JSON.parse(fs.readFileSync(configPath, 'utf8')); } catch (_) { }
        const assetFiles = [
          'images/backgrounds/classroom_rain.png',
          'images/characters/nanami.png',
          'images/characters/akari.png',
          'images/characters/rei.png',
          'images/ui/bottom_gradient.png', 'images/ui/dialogue_box.png', 'images/ui/date_label.png'
        ];
        const assets = Object.fromEntries(assetFiles.map(file => [file, panel.webview.asWebviewUri(vscode.Uri.file(path.join(root, 'game', file))).toString()]));
        panel.webview.postMessage({ type: 'init', data, assets });
      } else if (message.type === 'save') {
        try {
          if (!message.data || message.data.schema_version !== 1 || !message.data.scenes) throw new Error('Dados de composição inválidos.');
          fs.mkdirSync(path.dirname(configPath), { recursive: true });
          fs.writeFileSync(configPath, JSON.stringify(message.data, null, 2) + '\n', 'utf8');
          panel.webview.postMessage({ type: 'saved' });
        } catch (error) {
          panel.webview.postMessage({ type: 'saveError', message: error.message });
        }
      }
    });
  });
  context.subscriptions.push(disposable);
}

function deactivate() { }
module.exports = { activate, deactivate };
