print("Starting ONNX Runtime test...", flush=True)

import onnxruntime as ort

print("ONNX Runtime imported!", flush=True)

print("ONNX Runtime version:", ort.__version__, flush=True)

print("Available providers:", ort.get_available_providers(), flush=True)