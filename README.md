# AI Video Automation Platform

一个面向短视频工作流的 AI 自动化原型，公开版重点保留了“视频分镜分析”这条可直接运行的主链路，同时把脚本生成、分镜生成、视频生成、自动剪辑、自动发布等模块的骨架也整理出来，方便继续二次开发。

## 仓库定位

这个仓库不是已经完全闭环的商业成品，而是一个适合继续开源演进的原型：

- 已可运行：视频链接输入、视频下载、场景切分、关键帧描述、CSV 导出、基础前端界面
- 已保留骨架：脚本生成、分镜生成、ComfyUI 视频生成、智能剪辑、TTS、字幕、社媒发布
- 仍属实验性：视频生成实际落地、智能评分逻辑、任务编排接口、自动发布集成

## 目前真正可用的能力

### 1. 视频分镜分析

- 输入 B 站、抖音、小红书、YouTube 等视频链接
- 使用 `yt-dlp` 下载视频
- 使用 `PySceneDetect` 做场景切分，缺失时回退到 `ffmpeg` 抽帧
- 结合 VLM 对关键帧做导演语言描述
- 导出带时间码和场景描述的 CSV

### 2. 前端演示页

- `frontend/` 提供 Next.js 前端
- 分镜分析页可直接连接 Python 后端
- “视频生成”页保留交互原型，默认不保证后端接口全部闭环

### 3. 工作流骨架

- `services/script_service/`：主题生成脚本
- `services/storyboard_service/`：脚本转分镜 prompt
- `services/video_generation_service/`：ComfyUI 视频生成占位
- `services/editing_service/`：视频拼接与智能评分骨架
- `services/publishing_service/`：发布接口占位
- `services/xiaohongshu_service/`：图文生成实验模块

## 当前限制

- `services/video_generation_service/service.py` 还没有真正调用 ComfyUI，只返回占位路径
- `services/editing_service/intelligent_editor.py` 的评分仍是静态规则，不是成熟模型评分
- Python API 公开版当前只完整提供了“分镜分析”接口
- 前端里的脚本生成 / 视频生成流程主要用于展示未来的产品形态

## 技术栈

- 后端：FastAPI、Celery、Pydantic Settings
- 前端：Next.js 14、React 18、Tailwind CSS
- 视频处理：yt-dlp、ffmpeg、PySceneDetect
- 多模态：DashScope / 兼容 OpenAI 协议的 LLM 接口

## 目录结构

```text
.
├── core/                   # 配置与 Celery
├── frontend/               # Next.js 前端
├── services/               # 各类 AI / 视频处理服务
├── workers/                # 异步任务骨架
├── main.py                 # FastAPI 入口
├── video_downloader.py     # 视频下载
└── requirements.txt        # Python 依赖
```

## 快速开始

### 1. 后端

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload --port 8000
```

### 2. 前端

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

前端默认运行在 `http://localhost:13000`。

## 环境变量

根目录 `.env` 里最重要的是这几个变量：

- `LLM_API_KEY`：脚本生成 / 分镜生成使用的兼容 OpenAI 协议 LLM Key
- `DASHSCOPE_API_KEY`：关键帧图像理解使用
- `COMFYUI_URL`：视频生成骨架预留
- `FLOW2API_API_KEY`：小红书图文实验模块预留

`frontend/.env.local` 里可选配置：

- `BACKEND_API_URL`：Next.js 开发代理转发的后端地址，默认 `http://localhost:8000`
- `NEXT_PUBLIC_API_URL`：浏览器直接请求的后端地址；留空时走同源 `/api` 代理

## 公开版 API

当前公开版默认可用的接口：

```bash
GET  /health
POST /api/video/analyze
GET  /api/video/download/{task_id}
```

示例：

```bash
curl -X POST http://localhost:8000/api/video/analyze \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.youtube.com/watch?v=dQw4w9WgXcQ","threshold":27.0}'
```

## 为什么这个版本适合开源

- 去掉了本地密钥、内网地址、下载素材、缓存、构建产物和运行目录
- 保留了最有展示价值的分析主链路和前端入口
- 将实验性模块明确标记为 prototype，降低误解成本
- 结构上适合继续补任务队列、模型接入、鉴权和生产化部署

## 开发建议

如果你要把它继续做完整，可以优先补这几块：

1. 为脚本生成 / 分镜生成 / 视频生成补 FastAPI 路由
2. 接上真实的 ComfyUI workflow 和任务状态查询
3. 用真实评分模型替换 `IntelligentEditor` 的静态分数
4. 把自动发布模块从占位接口升级为可配置的 provider 适配层

## License

MIT
