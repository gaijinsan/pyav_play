import av

container = av.open("example.mp4")
for stream in container.streams:
    print(stream.type, stream.codec_context.name)

video_stream = container.streams.video[0]

for i, frame in enumerate(container.decode(video_stream)):
    if i <= 5:
        print(f"Frame {i}: {frame.pts}, {frame.time}, {frame.width}x{frame.height}")
    if i == 4:
        img = frame.to_image()
        img.save(f"frame{i}.jpg")

