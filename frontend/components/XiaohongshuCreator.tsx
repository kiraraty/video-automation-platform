"use client";

import { useState, useEffect } from "react";

export default function XiaohongshuCreator() {
  const [topic, setTopic] = useState("");
  const [content, setContent] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [qrCode, setQrCode] = useState<any>(null);
  const [isLoggedIn, setIsLoggedIn] = useState(false);

  const checkLogin = async () => {
    // TODO: 实现登录状态检查
  };

  const getQRCode = async () => {
    try {
      const res = await fetch("/api/xiaohongshu/login/qrcode");
      const data = await res.json();
      setQrCode(data);
    } catch (error) {
      console.error("获取二维码失败:", error);
    }
  };

  const generate = async () => {
    if (!topic.trim()) return;
    setLoading(true);
    try {
      const res = await fetch("/api/xiaohongshu/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic }),
      });
      const data = await res.json();
      setContent(data);
    } catch (error) {
      console.error("生成失败:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-xl shadow-lg p-8 border border-gray-100">
      <div className="flex items-center gap-3 mb-6">
        <div className="w-10 h-10 bg-red-100 rounded-full flex items-center justify-center">
          <span className="text-red-600 font-bold">📱</span>
        </div>
        <h2 className="text-2xl font-bold text-gray-800">小红书图文创作</h2>
      </div>

      {!isLoggedIn && (
        <div className="mb-6 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
          <p className="text-sm text-yellow-800 mb-3">需要先登录小红书账号</p>
          <button
            onClick={getQRCode}
            className="px-4 py-2 bg-red-500 text-white rounded-lg text-sm hover:bg-red-600"
          >
            获取登录二维码
          </button>
          {qrCode && (
            <div className="mt-4 text-center">
              <img src={qrCode.qr_image} alt="登录二维码" className="mx-auto w-48 h-48" />
              <p className="text-sm text-gray-600 mt-2">请使用小红书APP扫码登录</p>
            </div>
          )}
        </div>
      )}

      <div className="space-y-4">
        <input
          type="text"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          onKeyPress={(e) => e.key === "Enter" && generate()}
          placeholder="输入主题，例如：春季穿搭、护肤心得..."
          className="w-full px-4 py-3 border-2 border-gray-200 rounded-lg focus:border-red-500 focus:outline-none"
        />

        <button
          onClick={generate}
          disabled={loading || !topic.trim()}
          className="w-full px-6 py-3 bg-gradient-to-r from-red-500 to-pink-500 text-white rounded-lg font-medium hover:from-red-600 hover:to-pink-600 disabled:from-gray-400 disabled:to-gray-400"
        >
          {loading ? "生成中..." : "生成内容"}
        </button>

        {content && (
          <div className="mt-6 space-y-4">
            <div className="p-4 bg-red-50 rounded-lg">
              <h3 className="font-bold text-lg mb-2">{content.title}</h3>
              <p className="text-gray-700 whitespace-pre-wrap">{content.content}</p>
              <div className="mt-3 flex flex-wrap gap-2">
                {content.tags?.map((tag: string, i: number) => (
                  <span key={i} className="px-3 py-1 bg-red-100 text-red-600 rounded-full text-sm">
                    {tag}
                  </span>
                ))}
              </div>
            </div>

            <div className="grid grid-cols-3 gap-3">
              {content.images?.map((img: string, i: number) => (
                <img key={i} src={img} alt={`图${i + 1}`} className="w-full h-40 object-cover rounded-lg" />
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
