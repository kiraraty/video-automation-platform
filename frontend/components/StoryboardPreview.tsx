"use client";

import { useState } from "react";

interface Storyboard {
  scene: number;
  prompt: string;
  duration: number;
}

interface Props {
  script: string[];
  onStoryboardGenerated: (storyboard: Storyboard[]) => void;
}

export default function StoryboardPreview({ script, onStoryboardGenerated }: Props) {
  const [storyboard, setStoryboard] = useState<Storyboard[]>([]);
  const [loading, setLoading] = useState(false);

  const generateStoryboard = async () => {
    setLoading(true);
    try {
      const res = await fetch("/api/storyboard/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ script }),
      });
      const data = await res.json();
      setStoryboard(data.storyboard);
      onStoryboardGenerated(data.storyboard);
    } catch (error) {
      console.error("生成分镜失败:", error);
    } finally {
      setLoading(false);
    }
  };

  if (script.length === 0) return null;

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mt-6">
      <h2 className="text-2xl font-semibold mb-4">2. 生成分镜</h2>

      <button
        onClick={generateStoryboard}
        disabled={loading}
        className="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 disabled:bg-gray-400"
      >
        {loading ? "生成中..." : "生成分镜"}
      </button>

      {storyboard.length > 0 && (
        <div className="mt-4 grid grid-cols-2 gap-4">
          {storyboard.map((shot) => (
            <div key={shot.scene} className="p-4 border rounded-lg">
              <div className="flex justify-between mb-2">
                <span className="font-medium">场景 {shot.scene + 1}</span>
                <span className="text-sm text-gray-500">{shot.duration}秒</span>
              </div>
              <p className="text-sm text-gray-700">{shot.prompt}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
