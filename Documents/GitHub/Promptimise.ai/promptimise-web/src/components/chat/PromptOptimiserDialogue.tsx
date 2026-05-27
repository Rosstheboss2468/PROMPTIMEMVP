'use client';

import { useState } from "react";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";
import { Button } from "@/components/ui/button";
  import { Textarea } from "@/components/ui/textarea";

interface PromptOptimizerDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  originalPrompt: string;
  onSendOptimized: (optimizedPrompt: string, originalPrompt: string) => void;
  onSendOriginal: (prompt: string) => void;
}

export function PromptOptimizerDialog({
  open,
  onOpenChange,
  originalPrompt,
  onSendOptimized,
  onSendOriginal,
}: PromptOptimizerDialogProps) {
  const [optimizedPrompt, setOptimizedPrompt] = useState("");
  const [isOptimizing, setIsOptimizing] = useState(false);
  const [hasOptimized, setHasOptimized] = useState(false);

  const handleOptimize = async () => {
    setIsOptimizing(true);

    try {
      const response = await fetch("/api/optimize-prompt", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ prompt: originalPrompt }),
      });

      if (!response.ok) {
        throw new Error("Failed to optimize prompt");
      }

      const data = await response.json();
      setOptimizedPrompt(data.optimizedPrompt);
      setHasOptimized(true);
    } catch (error) {
      console.error("Error optimizing prompt:", error);
      alert("Failed to optimize prompt. Please try again.");
    } finally {
      setIsOptimizing(false);
    }
  };

  const handleSendOptimized = () => {
    if (optimizedPrompt.trim()) {
      onSendOptimized(optimizedPrompt, originalPrompt);
      handleClose();
    }
  };

  const handleSendOriginal = () => {
    onSendOriginal(originalPrompt);
    handleClose();
  };

  const handleClose = () => {
    setOptimizedPrompt("");
    setHasOptimized(false);
    onOpenChange(false);
  };

  return (
    <Dialog open={open} onOpenChange={handleClose}>
      <DialogContent className="sm:max-w-[600px]">
        <DialogHeader>
          <DialogTitle className="flex items-center gap-2">
            <span className="text-2xl">✨</span>
            Prompt Optimizer
          </DialogTitle>
          <DialogDescription>
            Improve your prompt with AI suggestions for better results.
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-4 py-4">
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">
              Original Prompt:
            </label>
            <Textarea
              value={originalPrompt}
              readOnly
              className="min-h-[100px] resize-none bg-gray-50"
            />
          </div>

          {!hasOptimized && (
            <Button
              onClick={handleOptimize}
              disabled={isOptimizing}
              className="w-full bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600"
            >
              {isOptimizing ? (
                <>
                  <svg className="mr-2 h-4 w-4 animate-spin" viewBox="0 0 24 24">
                    <circle
                      className="opacity-25"
                      cx="12"
                      cy="12"
                      r="10"
                      stroke="currentColor"
                      strokeWidth="4"
                      fill="none"
                    />
                    <path
                      className="opacity-75"
                      fill="currentColor"
                      d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
                    />
                  </svg>
                  Optimizing with AI...
                </>
              ) : (
                <>
                  <span className="mr-2">✨</span>
                  Optimize with AI
                </>
              )}
            </Button>
          )}

          {hasOptimized && (
            <div className="space-y-2">
              <label className="flex items-center gap-2 text-sm font-medium text-gray-700">
                <span className="text-green-500">✅</span>
                Optimized Prompt:
              </label>
              <Textarea
                value={optimizedPrompt}
                onChange={(e) => setOptimizedPrompt(e.target.value)}
                className="min-h-[150px] border-green-200 focus:border-green-500"
                placeholder="Your optimized prompt will appear here..."
              />
              <p className="text-xs text-gray-500">
                You can edit the optimized prompt before sending.
              </p>
            </div>
          )}
        </div>

        <DialogFooter>
          <div className="flex w-full items-center justify-between gap-2">
            <Button variant="outline" onClick={handleClose}>
              Cancel
            </Button>

            <div className="flex gap-2">
              <Button variant="outline" onClick={handleSendOriginal}>
                Use Original
              </Button>

              {hasOptimized && (
                <Button
                  onClick={handleSendOptimized}
                  className="bg-black hover:bg-gray-800"
                  disabled={!optimizedPrompt.trim()}
                >
                  <span className="mr-2">🚀</span>
                  Send Optimized
                </Button>
              )}
            </div>
          </div>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
