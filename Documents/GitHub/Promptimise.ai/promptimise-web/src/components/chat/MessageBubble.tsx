'use client';

import { Message } from "@/types/chat";
import { cn } from "@/lib/utils";

interface MessageBubbleProps {
  message: Message;
}

export function MessageBubble({ message }: MessageBubbleProps) {
  const isUser = message.role === "user";

  return (
    <div
      className={cn(
        "mb-4 flex w-full",
        isUser ? "justify-end" : "justify-start",
      )}
    >
      <div
        className={cn(
          "max-w-[80%] rounded-lg px-4 py-3",
          isUser
            ? "bg-black text-white"
            : "border border-gray-200 bg-gray-100 text-gray-900",
        )}
      >
        <div className="flex items-start gap-3">
          {!isUser && (
            <div className="flex h-6 w-6 flex-shrink-0 items-center justify-center rounded-full bg-gradient-to-br from-blue-500 to-purple-500 text-xs font-bold text-white">
              AI
            </div>
          )}
          <div className="min-w-0 flex-1">
            <p className="whitespace-pre-wrap break-words text-sm">
              {message.content}
            </p>
            {message.optimizedPrompt && (
              <div className="mt-2 border-t border-gray-300/50 pt-2">
                <p className="mb-1 text-xs text-gray-500">Optimized from:</p>
                <p className="text-xs italic text-gray-600">
                  {message.optimizedPrompt}
                </p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
