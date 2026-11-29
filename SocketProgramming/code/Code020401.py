# core/shared_state.py
def get_online_peers(self) -> List[PeerInfo]:
    with self._lock:
        return [dataclasses.replace(p) for p in
                sorted(self._peers.values(), key=lambda p: (p.name.lower(), p.peer_id))]

def append_message(self, peer_id: str, msg: ChatMessage) -> int:
    with self._lock:
        self._histories.setdefault(peer_id, []).append(msg)
        if peer_id != self._active_id and not msg.is_system and msg.sender_id == peer_id:
            self._unread[peer_id] = self._unread.get(peer_id, 0) + 1
        return self._unread.get(peer_id, 0)