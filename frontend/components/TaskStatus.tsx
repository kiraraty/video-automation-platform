"use client";

import { useEffect, useState } from "react";

interface Props {
  taskId: string;
}

export default function TaskStatus({ taskId }: Props) {
  const [status, setStatus] = useState<any>(null);

  useEffect(() => {
    const fetchStatus = async () => {
      try {
        const res = await fetch(`/api/task/${taskId}`);
        const data = await res.json();
        setStatus(data);

        if (data.status === "PENDING" || data.status === "STARTED") {
          setTimeout(fetchStatus, 2000);
        }
      } catch (error) {
        console.error("获取状态失败:", error);
      }
    };

    fetchStatus();
  }, [taskId]);

  if (!status) return <div>加载中...</div>;

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h2 className="text-2xl font-semibold mb-4">任务状态</h2>
      <div className="space-y-2">
        <p>
          <span className="font-medium">任务ID:</span> {taskId}
        </p>
        <p>
          <span className="font-medium">状态:</span>{" "}
          <span
            className={
              status.status === "SUCCESS"
                ? "text-green-600"
                : status.status === "FAILURE"
                ? "text-red-600"
                : "text-yellow-600"
            }
          >
            {status.status}
          </span>
        </p>
        {status.result && (
          <div className="mt-4 p-4 bg-gray-50 rounded">
            <pre className="text-sm">{JSON.stringify(status.result, null, 2)}</pre>
          </div>
        )}
      </div>
    </div>
  );
}
