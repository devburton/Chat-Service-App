import { useState } from "react"
import RoomList from "./components/RoomList"
import JoinPrompt from "./components/JoinPrompt"
import Chat from "./components/Chat"

export default function App() {
  const [view, setView] = useState("list")
  const [activeRoom, setActiveRoom] = useState(null)
  const [username, setUsername] = useState("")

  function handleJoin(room) {
    setActiveRoom(room)
    setView("join")
  }

  function handleEnter(name) {
    setUsername(name)
    setView("chat")
  }

  function handleLeave() {
    setActiveRoom(null)
    setUsername("")
    setView("list")
  }

  if (view === "chat") {
    return <Chat room={activeRoom} username={username} onLeave={handleLeave} />
  }

  return (
    <>
      <RoomList onJoin={handleJoin} />
      {view === "join" && (
        <JoinPrompt
          room={activeRoom}
          onEnter={handleEnter}
          onCancel={() => setView("list")}
        />
      )}
    </>
  )
}
