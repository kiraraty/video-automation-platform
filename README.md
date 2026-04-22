# AI Video Automation Platform

一个把视频理解、分镜抽取、脚本生成、视频生成、智能剪辑、配音字幕和自动发布串起来的 AI 视频工作流原型。

这个项目最值得展示的地方，不是“做了一个视频页面”，而是把短视频生产这件事拆成了一条完整的多模态流水线，并且已经把其中最有说服力的一段真正跑通了：  
**视频链接输入 -> 视频下载 -> 场景切分 -> 关键帧理解 -> CSV 分镜导出**

## 这个项目到底在干什么

如果把短视频自动化拆开看，大致有两类需求：

### 1. 反向理解已有视频

输入一个公开视频链接，系统会：

- 下载原视频
- 做场景切分
- 抽取关键帧
- 用 VLM 描述每个镜头的内容、景别、镜头运动和氛围
- 导出带时间码的分镜 CSV

这部分适合做：

- 视频拆解
- 爆款短视频结构分析
- 剪辑前的分镜整理
- 后续脚本重写 / 二创 / 素材编排

### 2. 正向生成视频工作流

项目里还保留了完整的生成链路骨架：

```text
Topic
  -> Script
  -> Storyboard
  -> Video Generation
  -> Intelligent Editing
  -> TTS
  -> Subtitle
  -> Publishing
```

这条链路目前还处于 prototype 阶段，但架构已经拆出来了，说明项目不是只做了一个单点功能，而是在做一套视频自动化系统。

## 为什么这个项目看起来会很强

### 1. 它跨了多个技术层，不是单点模型调用

这个项目把几类通常分开的能力放进了一条链路里：

- 视频抓取
- 视频处理
- 场景切分
- 多模态理解
- LLM 脚本生成
- 剪辑排序
- TTS / 字幕
- 前后端产品化展示

这让它不像一个“调用一次 API 的 Demo”，更像一个内容生产基础设施原型。

### 2. 已经有一段真实可运行的核心链路

公开版目前最完整、最适合展示的是：

```text
URL -> Download -> Scene Detect -> Keyframe VLM -> CSV Export
```

这条链路已经具备实际价值，因为它可以直接把一个公开视频拆成结构化分镜数据。

### 3. 项目形态已经接近平台，而不是脚本集合

- 有 FastAPI 后端
- 有 Next.js 前端
- 有 Celery 异步工作流骨架
- 有服务分层和独立模块
- 有配置系统和可替换 provider

这意味着它不是“拼几个 notebook”，而是在往平台化方向搭。

## 当前最值得展示的核心能力

### 1. 视频分镜分析

用户在前端输入视频链接后，系统会自动：

- 用 `yt-dlp` 下载视频
- 用 `PySceneDetect` 做场景检测
- 如果依赖不齐，则回退到 `ffmpeg` 抽帧
- 对每个关键帧调用 VLM，生成导演语言风格的镜头描述
- 生成带时间码、镜头描述、时长的 CSV

输出结果可以直接拿来：

- 做视频拆解研究
- 交给剪辑或运营复用
- 做内容模板归纳
- 做后续自动化脚本生成

### 2. 统一的视频自动化工作流骨架

虽然公开版还没有把整条生成链完全闭环，但模块已经完整拆出来：

- `script_service`: 主题 -> 脚本
- `storyboard_service`: 脚本 -> 分镜 prompt
- `video_generation_service`: 分镜 -> 视频片段
- `editing_service`: 多片段合成
- `intelligent_editor`: 评分、筛选、排序
- `tts_service`: 配音
- `subtitle_service`: 字幕
- `publishing_service`: 自动发布占位

这让仓库可以同时展示：

- 已跑通的分析主链路
- 对未来自动化视频平台的整体设计能力

## 系统流程

### 已跑通链路

```text
Video URL
  -> yt-dlp 下载
  -> PySceneDetect 切分镜头
  -> 保存关键帧
  -> DashScope / VLM 描述镜头
  -> 导出 Storyboard CSV
```

### 原型链路

```text
Topic
  -> LLM 生成脚本
  -> LLM 转分镜 Prompt
  -> ComfyUI 视频生成
  -> Intelligent Editor 评分筛选
  -> TTS
  -> Subtitle
  -> Social Publishing
```

## 模块状态

| 模块 | 当前状态 | 展示价值 |
| --- | --- | --- |
| 视频下载 | 已可用 | 说明项目能处理真实外部视频输入 |
| 场景切分 | 已可用 | 说明项目不仅是文本生成，还做视频结构解析 |
| 关键帧理解 | 已可用 | 多模态能力的核心亮点 |
| CSV 导出 | 已可用 | 输出可直接复用，不是只看页面 |
| 脚本生成 | 可运行但依赖 LLM 配置 | 展示内容生产方向 |
| 分镜生成 | 可运行但依赖 LLM 配置 | 展示生成链路中间层设计 |
| 视频生成 | 骨架已搭好 | 展示未来接 ComfyUI / Wan / CogVideoX 的能力 |
| 智能剪辑 | 规则原型 | 展示“自动编排”思路 |
| 自动发布 | 占位接口 | 展示平台化目标 |

## 前端展示的内容

前端首页现在会直接告诉访问者两件事：

- 分镜分析是公开版里真正可体验的部分
- 视频生成、自动剪辑、自动发布是保留出来的工作流骨架

这样做的好处是：

- 第一眼就知道项目核心
- 不会让人误以为仓库在吹一个完全没做完的平台
- 但同时能清楚看见你的产品想象力和技术拆解能力

## 一个典型输出长什么样

CSV 结果里会包含：

- 场景编号
- 开始时间
- 结束时间
- 时长
- 时间码
- 场景描述

场景描述不是简单的“画面里有什么”，而是偏导演语言的镜头描述，例如：

- 景别是全景 / 中景 / 特写
- 镜头是固定 / 推 / 拉 / 摇 / 移
- 主体动作和情绪变化
- 场景氛围

这让结果更适合内容分析和剪辑使用。

## 技术设计

### 后端

- FastAPI：提供 API
- Pydantic Settings：统一配置管理
- Celery：异步任务骨架
- 各类 service：把下载、理解、生成、剪辑、发布分成独立模块

### 视频处理

- `yt-dlp`：下载公开视频
- `PySceneDetect`：场景切分
- `ffmpeg`：抽帧与后处理 fallback

### 多模态与生成

- DashScope / VLM：关键帧理解
- OpenAI-compatible LLM：脚本与分镜生成
- ComfyUI：视频生成预留接入点
- Edge TTS：配音原型

### 前端

- Next.js 14
- React 18
- Tailwind CSS
- 开发态通过 `/api` rewrite 代理 Python 后端

## 项目结构

```text
video-automation-platform/
├── core/                         # 配置与 Celery
├── frontend/                     # Next.js 前端
├── services/
│   ├── video_understanding_service/
│   ├── script_service/
│   ├── storyboard_service/
│   ├── video_generation_service/
│   ├── editing_service/
│   ├── tts_service/
│   ├── subtitle_service/
│   ├── publishing_service/
│   └── xiaohongshu_service/
├── workers/                      # 异步任务骨架
├── main.py                       # FastAPI 入口
├── video_downloader.py           # 视频下载
└── requirements.txt
```

## 技术栈

- 后端：FastAPI、Celery、Pydantic Settings
- 前端：Next.js 14、React 18、Tailwind CSS
- 视频处理：yt-dlp、ffmpeg、PySceneDetect
- 多模态：DashScope / 兼容 OpenAI 协议的 LLM 接口

## 快速开始

### 1. 启动后端

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload --port 8000
```

### 2. 启动前端

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

默认访问地址：

- 后端：`http://localhost:8000`
- 前端：`http://localhost:13000`

## 环境变量

根目录 `.env` 里最重要的变量：

- `LLM_API_KEY`：脚本生成 / 分镜生成使用
- `DASHSCOPE_API_KEY`：关键帧图像理解使用
- `COMFYUI_URL`：视频生成骨架预留
- `FLOW2API_API_KEY`：小红书图文实验模块预留

`frontend/.env.local` 可选：

- `BACKEND_API_URL`：Next.js rewrite 代理的后端地址
- `NEXT_PUBLIC_API_URL`：浏览器直接请求后端地址；留空时走同源 `/api`

## 公开版 API

公开版当前默认可用：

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

## 适合展示给别人看的几个点

- 这不是“生成一段文案”的单点应用，而是一条视频自动化流水线
- 它既能理解已有视频，也能延展到自动生成视频
- 已经跑通了最有说服力的一段真实链路
- 同时保留了往平台化扩展的架构空间
- 里面既有 AI，也有视频处理、前后端协同和工作流拆解

## 当前边界

公开版需要诚实说明的地方：

- 视频生成服务目前还是 ComfyUI 接入骨架，没有真正产出视频
- 智能剪辑评分逻辑还是规则占位，不是成熟模型评分
- 自动发布仍是平台适配层占位
- 公开版后端目前完整暴露的是“分镜分析”主链路

但这不影响它作为一个很强的展示型项目，因为核心价值本来就不只是“现在能不能一键生成最终视频”，而是你已经把整条视频自动化系统拆清楚、搭出来，并且把其中最有说服力的部分做成了可运行产品。

## 开源版清理说明

公开仓已移除：

- 本地密钥与内网地址
- `.env`、素材下载目录、缓存和构建产物
- 测试脚本和本机绝对路径
- 本地运行结果文件

## License

MIT
