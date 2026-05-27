export type MessageRole = "user" | "assistant" | "system";

export type Message = {
  id: string;
  conversationId?: string | null;
  role: MessageRole;
  content: string;
  optimizedPrompt?: string | null;
  createdAt: Date;
};

export type Conversation = {
  id: string;
  userId: string;
  title?: string | null;
  messages: Message[];
  createdAt: Date;
  updatedAt?: Date | null;
};
