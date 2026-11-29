# ui/qt_signals.py
class AppSignals(QObject):
    peer_list_updated = Signal()
    system_notification = Signal(str)
    chat_message_received = Signal(str, object)    # (peer_id, ChatMessage)
    file_progress_updated = Signal(str, str, int)  # (peer_id, filename, % or <0 on error)
    peer_disconnected = Signal(str, str)           # (peer_id, reason)
    # 02 internal signals of subsystem C (backward-compatible with A & B):
    active_chat_changed = Signal(object, object, int)
    my_status_changed = Signal(str)