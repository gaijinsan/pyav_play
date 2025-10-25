import av

input_container = av.open("example.mp4")
output_container = av.open("example_ip.mp4", mode="w")

input_stream = input_container.streams.video[0]
output_stream = output_container.add_stream("libx264", rate=input_stream.average_rate)
output_stream.time_base = input_stream.time_base
output_stream.width = input_stream.width
output_stream.height = input_stream.height
output_stream.pix_fmt = input_stream.pix_fmt

# Disable B-frames
output_stream.codec_context.options = {"bf": "0"}

for frame in input_container.decode(video=0):
    for packet in output_stream.encode(frame):
        if packet:
            packet.stream = output_stream
            output_container.mux(packet)

# Flush encoder
for packet in output_stream.encode(None):
    if packet:
        packet.stream = output_stream
        output_container.mux(packet)

input_container.close()
output_container.close()
print("Re-encoded video with only P-frames written to output_ip.mp4")

