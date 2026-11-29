# network/tcp_manager.py (_receiver_loop)
if frame_type == FRAME_HELLO:
    hello_name, hello_port_str, hello_status = args[0], args[1], args[2]
    hello_port = int(hello_port_str)
    real_peer_id = f"{remote_ip}:{hello_port}"
    self._rebind_connection_peer_id(peer_id, real_peer_id, conn)
    peer_id = real_peer_id