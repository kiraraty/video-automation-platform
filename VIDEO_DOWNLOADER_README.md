# 视频下载器安装指南

## 依赖工具

### 1. yt-dlp（通用下载器）
```bash
pip install yt-dlp
```

### 2. BBDown（B站专用）
**Windows:**
- 下载：https://github.com/nilaoda/BBDown/releases
- 解压后将 BBDown.exe 添加到系统 PATH

**macOS:**
```bash
brew install bbdown
```

### 3. 小红书下载器（可选）
```bash
pip install xhs-downloader
```

## 使用方法

### 命令行
```bash
python video_downloader.py <视频链接>
```

### Web界面
```bash
# 启动后端
python video_downloader_api.py

# 打开浏览器访问
open video_downloader.html
```

## 支持平台

| 平台 | 工具 | 状态 |
|------|------|------|
| B站 | BBDown | ✅ 优先 |
| YouTube | yt-dlp | ✅ |
| 抖音/TikTok | yt-dlp | ✅ |
| Twitter/X | yt-dlp | ✅ |
| Instagram | yt-dlp | ✅ |
| 小红书 | yt-dlp | ⚠️ 部分支持 |
| 快手 | yt-dlp | ⚠️ 部分支持 |

## 下载位置

所有视频默认保存在 `./downloads` 目录
