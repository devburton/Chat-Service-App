import { useState } from "react"

export default function JoinPrompt({ room, onEnter, onCancel }) {
  const [username, setUsername] = useState("")

  function handleSubmit(e) {
    e.preventDefault()
    if (username.trim()) {
      onEnter(username.trim())
    }
  }

  return (
    <div className="modal-overlay">
      <div className="modal-card">
        <h2>Joining <span className="room-highlight">{room.name}</span></h2>
        <p>Pick a username to enter the room.</p>
        <form onSubmit={handleSubmit}>
          <input
            autoFocus
            value={username}
            onChange={e => setUsername(e.target.value)}
            placeholder="Username..."
            maxLength={50}
            required
          />
          <div className="modal-actions">
            <button type="button" className="btn-cancel" onClick={onCancel}>Cancel</button>
            <button type="submit" className="btn-enter">Enter</button>
          </div>
        </form>
      </div>
    </div>
  )
}
