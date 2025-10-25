import av, numpy as np

container = av.open("greyscale.mp4", mode="w")
stream = container.add_stream("mpeg4", rate=24)
stream.width = 320
stream.height = 240
stream.pix_fmt = "yuv420p"

for i in range(60):
    img = np.full((240, 320, 3), i * 4, dtype=np.uint8)
    frame = av.VideoFrame.from_ndarray(img, format="rgb24")
    packet = stream.encode(frame)
    if packet:
        container.mux(packet)

# Flush encoder
packet = stream.encode(None)
if packet:
    container.mux(packet)

container.close()

