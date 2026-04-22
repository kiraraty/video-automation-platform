"use client";

import { useState } from "react";

interface Props {
  script: string[];
  storyboard: any[];
  onTaskCreated: (taskId: string) => void;
}

export default function VideoGenerator({ script, storyboard, onTaskCreated }: Props) {
  const [loading, setLoading] = useState(false);
  const [duration, setDuration] = useState(600);

  const generateVideo = async () => {
    setLoading(true);
    try {
      const res = await fetch("/api/video/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          topic: script.join(" "),
          target_duration: duration,
        }),
      });
      const data = await res.json();
      onTaskCreated(data.task_id);
    } catch (error) {
      console.error("生成视频失败:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h2 className="text-2xl font-semibold mb-4">3. 生成视频</h2>

      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium mb-2">
            目标时长（秒）
          </label>
          <input
            type="number"
            value={duration}
            onChange={(e) => setDuration(Number(e.target.value))}
            className="w-full px-4 py-2 border rounded-lg"
            min="60"
            max="1800"
          />
          <p className="text-sm text-gray-500 mt-1">
            约 {Math.floor(duration / 60)} 分钟
          </p>
        </div>

        <div className="p-4 bg-blue-50 rounded-lg">
          <p className="text-sm text-gray-700">
            将生成约 {Math.floor(duration / 10)} 个视频片段，
            从 {Math.floor(duration / 10 * 1.5)} 个候选中智能筛选
          </p>
        </div>

        <button
          onClick={generateVideo}
          disabled={loading}
          className="w-full px-6 py-3 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:bg-gray-400 font-medium"
        >
          {loading ? "提交任务中..." : "开始生成视频"}
        </button>
      </div>
    </div>
  );
}
