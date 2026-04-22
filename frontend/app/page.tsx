"use client";

import { useState } from "react";
import ScriptPreview from "@/components/ScriptPreview";
import StoryboardPreview from "@/components/StoryboardPreview";
import VideoGenerator from "@/components/VideoGenerator";
import TaskStatus from "@/components/TaskStatus";
import VideoAnalyzer from "@/components/VideoAnalyzer";

type Tab = "generate" | "analyze";

export default function Home() {
  const [activeTab, setActiveTab] = useState<Tab>("analyze");
  const [script, setScript] = useState<string[]>([]);
  const [storyboard, setStoryboard] = useState<any[]>([]);
  const [taskId, setTaskId] = useState<string>("");

  return (
    <main className="min-h-screen bg-slate-100 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        <section className="mb-8 rounded-3xl border border-slate-200 bg-white px-8 py-10 shadow-lg shadow-slate-200/60">
          <div className="mb-4 flex flex-wrap gap-2">
            <span className="rounded-full bg-slate-900 px-3 py-1 text-xs font-semibold uppercase tracking-[0.2em] text-white">
              Open-Source Prototype
            </span>
            <span className="rounded-full bg-emerald-100 px-3 py-1 text-xs font-medium text-emerald-700">
              分镜分析可直接体验
            </span>
            <span className="rounded-full bg-amber-100 px-3 py-1 text-xs font-medium text-amber-700">
              视频生成与发布仍是骨架
            </span>
          </div>

          <h1 className="mb-4 text-4xl font-bold tracking-tight text-slate-900">
            AI Video Automation Platform
          </h1>
          <p className="max-w-3xl text-base leading-7 text-slate-600">
            公开版当前保留了从视频链接输入、场景切分、关键帧描述到 CSV 导出的完整分析链路。
            脚本生成、视频生成、自动剪辑和自动发布模块作为工作流原型保留，方便继续二次开发。
          </p>
        </section>

        <div className="mb-3 flex justify-center">
          <div className="inline-flex rounded-xl bg-white p-1 shadow-sm">
            <button
              onClick={() => setActiveTab("analyze")}
              className={`px-6 py-2 rounded-lg font-medium transition ${
                activeTab === "analyze"
                  ? "bg-slate-900 text-white"
                  : "text-slate-600 hover:bg-slate-100"
              }`}
            >
              视频分镜分析
            </button>
            <button
              onClick={() => setActiveTab("generate")}
              className={`px-6 py-2 rounded-lg font-medium transition ${
                activeTab === "generate"
                  ? "bg-slate-900 text-white"
                  : "text-slate-600 hover:bg-slate-100"
              }`}
            >
              视频生成
            </button>
          </div>
        </div>
        <p className="mb-8 text-center text-sm text-slate-500">
          公开版中“视频生成”页主要用于展示交互和流程骨架，默认不保证后端接口全部闭环。
        </p>

        {activeTab === "analyze" && <VideoAnalyzer />}

        {activeTab === "generate" && (
          <>
            <ScriptPreview onScriptGenerated={setScript} />

            <StoryboardPreview
              script={script}
              onStoryboardGenerated={setStoryboard}
            />

            {storyboard.length > 0 && (
              <div className="mt-6">
                <VideoGenerator
                  script={script}
                  storyboard={storyboard}
                  onTaskCreated={setTaskId}
                />
              </div>
            )}

            {taskId && (
              <div className="mt-8">
                <TaskStatus taskId={taskId} />
              </div>
            )}
          </>
        )}
      </div>
    </main>
  );
}
