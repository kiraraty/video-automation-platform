"use client";

import { useState } from "react";

interface Props {
  onScriptGenerated: (script: string[]) => void;
}

export default function ScriptPreview({ onScriptGenerated }: Props) {
  const [topic, setTopic] = useState("");
  const [script, setScript] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generateScript = async () => {
    if (!topic.trim()) return;

    setLoading(true);
    setError("");
    try {
      const res = await fetch("/api/script/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic }),
      });

      if (!res.ok) throw new Error("生成失败");

      const data = await res.json();
      setScript(data.script);
      onScriptGenerated(data.script);
    } catch (error) {
      setError("生成脚本失败，请重试");
      console.error("生成脚本失败:", error);
    } finally {
      setLoading(false);
    }
  };

  const editLine = (index: number, newText: string) => {
    const newScript = [...script];
    newScript[index] = newText;
    setScript(newScript);
    onScriptGenerated(newScript);
  };

  return (
    <div className="bg-white rounded-xl shadow-lg p-8 border border-gray-100">
      <div className="flex items-center gap-3 mb-6">
        <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
          <span className="text-blue-600 font-bold">1</span>
        </div>
        <h2 className="text-2xl font-bold text-gray-800">生成脚本</h2>
      </div>

      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            视频主题
          </label>
          <input
            type="text"
            value={topic}
            onChange={(e) => setTopic(e.target.value)}
            onKeyPress={(e) => e.key === "Enter" && generateScript()}
            placeholder="例如：罗马帝国的兴衰、AI技术发展史..."
            className="w-full px-4 py-3 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none transition"
          />
        </div>

        <button
          onClick={generateScript}
          disabled={loading || !topic.trim()}
          className="w-full px-6 py-3 bg-gradient-to-r from-blue-600 to-blue-700 text-white rounded-lg font-medium hover:from-blue-700 hover:to-blue-800 disabled:from-gray-400 disabled:to-gray-400 transition shadow-md hover:shadow-lg"
        >
          {loading ? (
            <span className="flex items-center justify-center gap-2">
              <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"/>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"/>
              </svg>
              生成中...
            </span>
          ) : (
            "生成脚本"
          )}
        </button>

        {error && (
          <div className="p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
            {error}
          </div>
        )}

        {script.length > 0 && (
          <div className="mt-6 p-6 bg-gradient-to-br from-gray-50 to-blue-50 rounded-lg border border-gray-200">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-gray-800">生成的脚本</h3>
              <span className="text-sm text-gray-500">{script.length} 个场景</span>
            </div>
            <div className="space-y-3">
              {script.map((line, i) => (
                <div key={i} className="flex gap-3 items-start">
                  <span className="flex-shrink-0 w-6 h-6 bg-blue-600 text-white rounded-full flex items-center justify-center text-sm font-medium">
                    {i + 1}
                  </span>
                  <input
                    type="text"
                    value={line}
                    onChange={(e) => editLine(i, e.target.value)}
                    className="flex-1 px-3 py-2 bg-white border border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none"
                  />
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
