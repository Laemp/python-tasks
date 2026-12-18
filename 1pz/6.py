def pack_message(text):
    payload = text.encode("utf-8")
    length = len(payload)

    if length > 65535:
        raise ValueError()

    header = bytes([length // 256, length % 256])

    return header + payload

def unpack_message(packet):
    if len(packet) < 2:
        raise ValueError()

    length = packet[0] * 256 + packet[1]
    payload = packet[2:]

    if len(payload) != length:
        raise ValueError()

    return payload.decode("utf-8")

print(pack_message("кот").hex())
print(unpack_message(bytes.fromhex("0006d0bad0bed182")))
print(pack_message(""))