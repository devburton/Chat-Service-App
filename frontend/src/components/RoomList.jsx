import { useState, useEffect } from "react"

export default function RoomList({ onJoin }) {
  const [rooms, setRooms] = useState([])
  const [roomName, setRoomName] = useState("")
  const [error, setError] = useState("")

  useEffect(() => {
    fetch("http://localhost:8000/rooms")
      .then(r => r.json())
      .then(data => setRooms(data))
  }, [])

  async function handleCreate(e) {
    e.preventDefault()
    setError("")

    const res = await fetch("http://localhost:8000/rooms", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name: roomName })
    })

    if (!res.ok) {
      setError("That room name is already taken")
      return
    }

    const newRoom = await res.json()
    setRooms([...rooms, newRoom])
    setRoomName("")
  }

  async function handleDelete(id) {
    await fetch(`http://localhost:8000/rooms/${id}`, { method: "DELETE" })
    setRooms(rooms.filter(r => r.id !== id))
  }

  return (
    <div className="room-list">
      <h1>Chat Rooms</h1>

      <form className="create-form" onSubmit={handleCreate}>
        <input
          value={roomName}
          onChange={e => setRoomName(e.target.value)}
          placeholder="Room name..."
          required
        />
        <button type="submit" className="btn-create">Create</button>
      </form>

      {error && <p className="error-msg">{error}</p>}

      <ul className="rooms">
        {rooms.length === 0 && <p className="no-rooms">No rooms yet.</p>}
        {rooms.map(room => (
          <li key={room.id} className="room-item">
            <div className="room-item-info">
              <span>{room.name}</span>
              <span className="room-online">{room.active_users} online</span>
            </div>
            <div className="room-item-actions">
              <button className="btn-join" onClick={() => onJoin(room)}>Join</button>
              <button className="btn-delete" onClick={() => handleDelete(room.id)}>Delete</button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  )
}
