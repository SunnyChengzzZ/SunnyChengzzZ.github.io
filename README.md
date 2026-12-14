# 耍起嘛

一个极简静态页面：点中间那个圆图标，弹出「耍起嘛！」。

## 结构

- `index.html`：全部内容（HTML + CSS + JS 内联，单文件，无依赖、无构建）

## 本地预览

直接双击 `index.html`，或在该目录起个静态服务：

```bash
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000
```

## 线上地址

GitHub Pages 自动发布：仓库 Settings → Pages → Source 选 `main` / `root`。

## 换成自己的域名

1. 买域名（阿里云 / 腾讯云 / Cloudflare 等）
2. 仓库根目录放一个 `CNAME` 文件，内容是一行域名，例如 `example.com`
3. 域名商后台加解析：
   - 根域名 `example.com` → A 记录指向 185.199.108.153 / 185.199.109.153 / 185.199.110.153 / 185.199.111.153
   - `www` → CNAME 指向 `<用户名>.github.io`
4. 等十几分钟，HTTPS 证书自动签发
