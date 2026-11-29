# network/file_transfer.py (receive_file_stream)
except Exception as exc:
    if os.path.exists(save_path):
        try:    
            os.remove(save_path)  # Completely remove partial file.
        except OSError:
            pass
    if not completed:
        self.signals.file_progress_updated.emit(peer_id, saved_name, -1)
        self.signals.system_notification.emit(
            f'[!] Error receiving file "{saved_name}" (corrupted file deleted): {exc}.'
        )
    raise