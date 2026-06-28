# Network Encrypt Decrept

Simple TCP demo that sends an AES-encrypted message from a client to a server, then decrypts it on the server side.

## Files

- `client.py` - encrypts and sends a message
- `main.py` - receives and decrypts the message

## Requirements

- Python 3.10+
- `pycryptodome`

## Run

1. Start the server:

```bash
python main.py
```

2. In another terminal, run the client:

```bash
python client.py
```

## Notes

- This is a local demo only.
- The AES key must match in both files.

