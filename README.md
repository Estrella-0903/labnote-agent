# LabNote Agent 项目介绍页

这是用于“智博会 OPC 主题专刊”的 LabNote Agent 项目介绍静态网页。页面面向高校、科研机构、AI 技术伙伴和潜在产业合作方，可部署到 GitHub Pages、Vercel 或 Netlify，并在部署后生成适合印刷的项目二维码。

## 1. 如何本地预览页面

进入项目目录：

```powershell
cd C:\Users\ASUS\Documents\Codex\2026-07-10\labnote-agent-opc-1-labnote-agent\outputs\labnote-profile-github
```

方式一：直接双击打开 `index.html`。

方式二：使用 Python 启动本地预览服务：

```powershell
python -m http.server 8000
```

然后在浏览器打开：

```text
http://localhost:8000
```

## 2. 如何部署到 GitHub Pages

1. 新建一个 GitHub 仓库。
2. 将本目录中的 `index.html`、`styles.css`、`script.js`、`assets`、`generate_qr.py` 和 `README.md` 上传到仓库根目录。
3. 打开仓库的 `Settings`。
4. 进入 `Pages`。
5. 在 `Build and deployment` 中选择 `Deploy from a branch`。
6. 选择 `main` 分支和 `/root` 目录。
7. 保存后等待 GitHub Pages 生成公网地址。

部署完成后，公网地址通常类似：

```text
https://你的用户名.github.io/你的仓库名/
```

## 3. 如何部署到 Vercel

1. 登录 Vercel。
2. 选择 `Add New Project`。
3. 导入包含本项目文件的 GitHub 仓库。
4. Framework Preset 选择 `Other`。
5. Build Command 留空。
6. Output Directory 留空或使用默认设置。
7. 点击 Deploy。

部署完成后，Vercel 会提供一个公网地址，通常类似：

```text
https://你的项目名.vercel.app/
```

## 4. 部署完成后在哪里填写 PUBLIC_URL

打开 `generate_qr.py`，找到：

```python
PUBLIC_URL = "https://YOUR-PUBLIC-LABNOTE-PROFILE-URL"
```

将它替换为真实公网项目介绍页面地址，例如：

```python
PUBLIC_URL = "https://你的用户名.github.io/你的仓库名/"
```

或：

```python
PUBLIC_URL = "https://你的项目名.vercel.app/"
```

## 5. 如何安装二维码依赖

二维码脚本需要 `qrcode` 和 `Pillow`：

```powershell
pip install qrcode[pil] pillow
```

## 6. 如何执行 generate_qr.py

确认已经把 `PUBLIC_URL` 替换为真实公网地址后，在项目目录运行：

```powershell
python generate_qr.py
```

成功后会生成：

```text
assets/qr/labnote_project_qr.png
assets/qr/labnote_project_qr.svg
```

终端会输出：

```text
QR Code Generated Successfully
Target URL: [实际URL]
PNG: assets/qr/labnote_project_qr.png
SVG: assets/qr/labnote_project_qr.svg
```

## 7. 为什么不能使用 localhost 生成印刷二维码

`localhost`、`127.0.0.1`、`file://` 和本地文件路径只能在当前电脑上访问。现场观众用手机扫码时，手机无法访问你的电脑本地页面，因此二维码会失效。

用于印刷的二维码必须指向真实公网地址，例如 GitHub Pages、Vercel 或 Netlify 部署后的页面链接。这样观众在会场使用手机扫码时，才能稳定打开 LabNote Agent 项目介绍页。
