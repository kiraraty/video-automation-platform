"use client";

import { useState } from "react";

interface Scene {
  scene_id: number;
  start_time: number;
  end_time: number;
  duration: number;
  keyframe_path: string;
  description: string;
}

interface AnalyzeResponse {
  task_id: string;
  video_path: string;
  storyboard: Scene[];
  csv_download_url: string;
  error?: string;
}

export default function VideoAnalyzer() {
  const [url, setUrl] = useState("");
  const [threshold, setThreshold] = useState(27.0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState<AnalyzeResponse | null>(null);

  const API_BASE = (process.env.NEXT_PUBLIC_API_URL || "").replace(/\/$/, "");

  const analyzeVideo = async () => {
    if (!url.trim()) {
      setError("请输入视频链接");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch(`${API_BASE}/api/video/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url, threshold }),
      });

      const data: AnalyzeResponse = await response.json();

      if (data.error) {
        setError(data.error);
      } else {
        setResult(data);
      }
    } catch (err) {
      setError("请求失败，请检查后端服务是否启动");
    } finally {
      setLoading(false);
    }
  };

  const downloadCSV = () => {
    if (!result) return;
    const link = document.createElement("a");
    link.href = `${API_BASE}${result.csv_download_url}`;
    link.download = `storyboard_${result.task_id}.csv`;
    link.click();
  };

  const formatTime = (seconds: number) => {
    const mins = Math.floor(seconds / 60);
    const secs = Math.floor(seconds % 60);
    return `${mins.toString().padStart(2, "0")}:${secs.toString().padStart(2, "0")}`;
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h2 className="text-2xl font-bold mb-4">视频分镜分析</h2>
      
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            视频链接
          </label>
          <input
            type="text"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            placeholder="输入 B站/抖音/小红书/YouTube 等视频链接"
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            场景检测阈值 (越小越敏感，推荐 27.0)
          </label>
          <input
            type="number"
            value={threshold}
            onChange={(e) => setThreshold(Number(e.target.value))}
            step={0.5}
            min={10}
            max={50}
            className="w-32 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
          />
        </div>

        <button
          onClick={analyzeVideo}
          disabled={loading}
          className={`w-full py-3 rounded-lg font-medium transition ${
            loading
              ? "bg-gray-300 text-gray-500 cursor-not-allowed"
              : "bg-blue-600 text-white hover:bg-blue-700"
          }`}
        >
          {loading ? "分析中..." : "开始分析"}
        </button>

        {error && (
          <div className="p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
            {error}
          </div>
        )}

        {result && (
          <div className="mt-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-lg font-semibold">分镜结果 ({result.storyboard.length} 个场景)</h3>
              <button
                onClick={downloadCSV}
                className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 flex items-center gap-2"
              >
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                </svg>
                下载 CSV
              </button>
            </div>

            <div className="overflow-x-auto">
              <table className="w-full border-collapse">
                <thead>
                  <tr className="bg-gray-100">
                    <th className="border px-4 py-2 text-left">场景</th>
                    <th className="border px-4 py-2 text-left">时间码</th>
                    <th className="border px-4 py-2 text-left">时长</th>
                    <th className="border px-4 py-2 text-left">场景描述</th>
                  </tr>
                </thead>
                <tbody>
                  {result.storyboard.map((scene) => (
                    <tr key={scene.scene_id} className="hover:bg-gray-50">
                      <td className="border px-4 py-2 font-medium">{scene.scene_id}</td>
                      <td className="border px-4 py-2 font-mono text-sm">
                        {formatTime(scene.start_time)} - {formatTime(scene.end_time)}
                      </td>
                      <td className="border px-4 py-2 text-sm text-gray-600">
                        {scene.duration.toFixed(1)}s
                      </td>
                      <td className="border px-4 py-2 text-sm">{scene.description}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
