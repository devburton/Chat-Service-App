import { useState, useEffect, useRef } from "react"

export default function Chat({ room, username, onLeave }) {
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState("")
  const [onlineCount, setOnlineCount] = useState(room.active_users)
  const [connected, setConnected] = useState(false)
  const wsRef = useRef(null)
  const bottomRef = useRef(null)

  useEffect(() => {
    fetch(`http://localhost:8000/rooms/${room.id}/messages`)
      .then(r => r.json())
      .then(history => {
        const formatted = history.map(m => ({ ...m, type: "msg" }))
        setMessages(formatted)
      })

    const socket = new WebSocket(`ws://localhost:8000/ws/${room.id}/${username}`)
    wsRef.current = socket

    socket.onopen = () => setConnected(true)
    socket.onclose = () => setConnected(false)

    socket.onmessage = (e) => {
      const data = JSON.parse(e.data)

      if (data.event === "message") {
        setMessages(prev => [...prev, { ...data, type: "msg" }])
      } else {
        setOnlineCount(data.active_users)
        const text = `${data.username} ${data.event === "join" ? "joined" : "left"}`
        setMessages(prev => [...prev, { id: Date.now(), type: "event", text }])
      }
    }

    return () => socket.close()
  }, [])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  function sendMessage(e) {
    e.preventDefault()
    if (!input.trim()) return
    wsRef.current.send(input.trim())
    setInput("")
  }

  return (
    <div className="chat-container">
      <div className="chat-header">
        <div>
          <h2>{room.name}</h2>
          <div className="chat-status">
            <span className={`dot ${connected ? "green" : "red"}`} />
            {connected ? "Connected" : "Disconnected"}
          </div>
        </div>
        <div className="chat-header-right">
          <span className="online-count">{onlineCount} online</span>
          <button className="btn-leave" onClick={onLeave}>Leave</button>
        </div>
      </div>

      <div className="messages">
        {messages.map(m =>
          m.type === "msg" ? (
            <div key={m.id} className={`msg ${m.username === username ? "mine" : ""}`}>
              <span className="msg-user">{m.username}</span>
              <span className="msg-bubble">{m.content}</span>
            </div>
          ) : (
            <div key={m.id} className="system-event">{m.text}</div>
          )
        )}
        <div ref={bottomRef} />
      </div>

      <form className="chat-input-row" onSubmit={sendMessage}>
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          placeholder="Type a message..."
          disabled={!connected}
        />
        <button type="submit" className="btn-send" disabled={!connected || !input.trim()}>
          Send
        </button>
      </form>
    </div>
  )
}
