import React, { useEffect, useRef, useState } from "react";
import { Bot, Check, Copy, Mic, MicOff, Send, Volume2, VolumeX, X } from "lucide-react";
import { api } from "../../api/endpoints";

function FormattedMessage({ text }) {
  const lines = text.split("\n");
  const blocks = [];
  let i = 0;

  while (i < lines.length) {
    if (lines[i].trim().startsWith("|") && i + 1 < lines.length && lines[i + 1].includes("---")) {
      const tableLines = [];
      while (i < lines.length && lines[i].trim().startsWith("|")) {
        tableLines.push(lines[i].trim());
        i++;
      }
      const parseRow = (row) =>
        row
          .split("|")
          .slice(1, -1)
          .map((cell) => cell.trim());
      const headers = parseRow(tableLines[0]);
      const rows = tableLines.slice(2).map(parseRow);
      blocks.push({ type: "table", headers, rows });
    } else {
      blocks.push({ type: "text", content: lines[i] });
      i++;
    }
  }

  return (
    <div className="space-y-1.5 text-sm leading-relaxed">
      {blocks.map((block, idx) =>
        block.type === "table" ? (
          <div key={idx} className="overflow-x-auto my-2 rounded-lg border border-slate-200">
            <table className="w-full text-xs text-left border-collapse">
              <thead className="bg-slate-100 text-slate-700">
                <tr>
                  {block.headers.map((h, hi) => (
                    <th key={hi} className="px-2.5 py-1.5 font-semibold border-b border-slate-200 whitespace-nowrap">
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 bg-white">
                {block.rows.map((r, ri) => (
                  <tr key={ri}>
                    {r.map((cell, ci) => (
                      <td key={ci} className="px-2.5 py-1.5 whitespace-nowrap text-slate-700">
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <p key={idx} className="whitespace-pre-wrap">
            {block.content}
          </p>
        )
      )}
    </div>
  );
}

export default function ChatWidget() {
  const [open, setOpen] = useState(false);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [listening, setListening] = useState(false);
  const [voiceReply, setVoiceReply] = useState(false);
  const [voiceLang, setVoiceLang] = useState("en-IN");
  const [copiedIdx, setCopiedIdx] = useState(null);
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Hi! I'm your Boutique ERP AI Agent. Ask me to create/cancel orders, update stock, check low stock, or query your database.",
    },
  ]);

  const bottomRef = useRef(null);
  const recognitionRef = useRef(null);
  const listeningRef = useRef(false);
  const silenceTimerRef = useRef(null);

  useEffect(() => {
    if (open) {
      bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages, loading, open]);

  function stopMic() {
    listeningRef.current = false;
    setListening(false);
    clearTimeout(silenceTimerRef.current);
    recognitionRef.current?.stop();
  }

  function resetSilenceTimer() {
    clearTimeout(silenceTimerRef.current);
    silenceTimerRef.current = setTimeout(() => {
      stopMic();
    }, 60000);
  }

  function toggleMic() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
      alert("Voice input is not supported in this browser. Please use Chrome or Edge.");
      return;
    }

    if (listeningRef.current) {
      stopMic();
      return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = voiceLang;
    recognition.continuous = true;
    recognition.interimResults = true;

    recognition.onresult = (event) => {
      resetSilenceTimer();
      const transcript = Array.from(event.results)
        .map((r) => r[0].transcript)
        .join("");
      setInput(transcript);
    };

    recognition.onerror = () => stopMic();
    recognition.onend = () => {
      if (listeningRef.current) {
        try {
          recognition.start();
        } catch {
          stopMic();
        }
      }
    };

    recognitionRef.current = recognition;
    listeningRef.current = true;
    setListening(true);
    recognition.start();
    resetSilenceTimer();
  }

  function speakText(text) {
    if (!voiceReply || !("speechSynthesis" in window)) return;
    window.speechSynthesis.cancel();
    const clean = text
      .split("\n")
      .filter((line) => !line.trim().startsWith("|"))
      .join(" ")
      .replace(/[*_`#]/g, "")
      .trim();
    if (!clean) return;
    const utterance = new SpeechSynthesisUtterance(clean);
    utterance.lang = voiceLang;
    window.speechSynthesis.speak(utterance);
  }

  function handleCopy(text, idx) {
    navigator.clipboard.writeText(text);
    setCopiedIdx(idx);
    setTimeout(() => setCopiedIdx(null), 1500);
  }

  async function handleSend(e) {
    e?.preventDefault();
    if (!input.trim() || loading) return;

    const userMsg = input.trim();
    setInput("");
    setMessages((prev) => [...prev, { role: "user", text: userMsg }]);
    setLoading(true);

    try {
      const res = await api.chatWithAgent(userMsg);
      setMessages((prev) => [...prev, { role: "assistant", text: res.reply }]);
      speakText(res.reply);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", text: `Error: ${err.message}` },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="fixed bottom-20 right-4 md:bottom-5 md:right-5 z-40">
      {!open ? (
        <button
          onClick={() => setOpen(true)}
          className="flex items-center gap-2 bg-indigo-600 text-white px-4 py-3 rounded-full shadow-lg hover:bg-indigo-700 cursor-pointer"
        >
          <Bot className="w-5 h-5" />
          <span className="text-sm font-medium hidden sm:inline">AI Assistant</span>
        </button>
      ) : (
        <div className="w-[calc(100vw-2rem)] sm:w-[420px] h-[72vh] max-h-[540px] bg-white border border-slate-200 rounded-2xl shadow-2xl flex flex-col overflow-hidden">
          <div className="bg-slate-900 text-white px-4 py-3 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <Bot className="w-5 h-5 text-indigo-400" />
              <span className="font-semibold text-sm">Boutique AI Agent</span>
            </div>
            <div className="flex items-center gap-2">
              <select
                value={voiceLang}
                onChange={(e) => setVoiceLang(e.target.value)}
                title="Voice Language"
                className="bg-slate-800 text-slate-200 text-xs rounded px-1.5 py-1 border border-slate-700 cursor-pointer"
              >
                <option value="en-IN">EN</option>
                <option value="ta-IN">தமிழ்</option>
              </select>
              <button
                type="button"
                onClick={() => {
                  if (voiceReply) window.speechSynthesis?.cancel();
                  setVoiceReply((v) => !v);
                }}
                title={voiceReply ? "Mute voice reply" : "Enable voice reply"}
                className={`p-1 rounded cursor-pointer ${
                  voiceReply ? "text-emerald-400" : "text-slate-400 hover:text-white"
                }`}
              >
                {voiceReply ? <Volume2 className="w-4 h-4" /> : <VolumeX className="w-4 h-4" />}
              </button>
              <button onClick={() => setOpen(false)} className="text-slate-400 hover:text-white cursor-pointer">
                <X className="w-4 h-4" />
              </button>
            </div>
          </div>

          <div className="flex-1 p-4 overflow-y-auto space-y-3 bg-slate-50">
            {messages.map((m, idx) => (
              <div
                key={idx}
                className={`relative max-w-[90%] rounded-xl px-3.5 py-2.5 ${
                  m.role === "user"
                    ? "ml-auto bg-indigo-600 text-white text-sm whitespace-pre-wrap"
                    : "bg-white border border-slate-200 text-slate-800 pr-8"
                }`}
              >
                {m.role === "assistant" && (
                  <button
                    type="button"
                    onClick={() => handleCopy(m.text, idx)}
                    title="Copy reply"
                    className="absolute top-2 right-2 text-slate-400 hover:text-slate-700 cursor-pointer"
                  >
                    {copiedIdx === idx ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
                  </button>
                )}
                {m.role === "assistant" ? <FormattedMessage text={m.text} /> : m.text}
              </div>
            ))}
            {loading && <p className="text-xs text-slate-400">Thinking...</p>}
            <div ref={bottomRef} />
          </div>

          <form onSubmit={handleSend} className="p-3 border-t border-slate-200 flex gap-2 bg-white">
            <button
              type="button"
              onClick={toggleMic}
              title={listening ? "Stop listening (auto-stops after 60s silence)" : "Speak"}
              className={`px-2.5 py-2 rounded-lg border transition cursor-pointer ${
                listening
                  ? "bg-rose-600 text-white border-rose-600 animate-pulse"
                  : "bg-slate-100 text-slate-700 border-slate-300 hover:bg-slate-200"
              }`}
            >
              {listening ? <MicOff className="w-4 h-4" /> : <Mic className="w-4 h-4" />}
            </button>
            <textarea
              rows={1}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter" && !e.shiftKey) {
                  e.preventDefault();
                  handleSend(e);
                }
              }}
              placeholder={listening ? "Listening (60s silence timeout)..." : "Ask anything... (Shift+Enter for new line)"}
              className="flex-1 px-3 py-2 border border-slate-300 rounded-lg text-sm resize-none focus:outline-none focus:ring-2 focus:ring-indigo-500 max-h-24 overflow-y-auto"
            />
            <button
              type="submit"
              disabled={loading}
              className="bg-indigo-600 text-white px-3 py-2 rounded-lg hover:bg-indigo-700 disabled:opacity-50 cursor-pointer"
            >
              <Send className="w-4 h-4" />
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
