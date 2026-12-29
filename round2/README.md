# ModelProof Round 2 demo

Proves a model has not been tampered with before inference, anchored to Arweave proof tx `8Fw3X6381ocPzuyaGtPsOhcSrGbHWudVLo5TfD82orc`.

- Clean weights: `CLEAN`, attestation issued.
- One flipped weight: `TAMPERED`, bad chunk reported, inference `REFUSED`.

Run locally:

```bash
python3 test_round2.py
python3 server.py
# GET /health  /manifest  /attest  on port 8000
```

Docker image (Docker Hub username: `remmylof`):

```bash
docker build -t remmylof/modelproof-demo:latest .
docker run -p 8000:8000 remmylof/modelproof-demo:latest
```

Nosana: Simple deployment, replica 1, PREMIUM market, 60-minute timeout, image `remmylof/modelproof-demo:latest`, port 8000. Capture `/attest`, then stop the deployment immediately.
