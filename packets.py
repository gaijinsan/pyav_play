import argparse
import av

parser = argparse.ArgumentParser()
parser.add_argument("type", choices=["metadata", "delta", "kf_split", "kf_images"])
args = parser.parse_args()

container = av.open("example.mp4")
video_stream = container.streams.video[0]

if args.type == "metadata": 
    for i, packet in enumerate(container.demux(video_stream)):
        print(f"Packet {i}: stream={packet.stream.index}, pts={packet.pts}, dts={packet.dts}, "
            f"keyframe={packet.is_keyframe}, size={packet.size}")
        if i == 20:
            break

elif args.type == "kf_images":
    keyframe_index = 0
    for packet in container.demux(video_stream):
        if not packet.is_keyframe:
            continue  # skip deltas

        for frame in packet.decode():
            if frame.key_frame:
                img = frame.to_image()
                img.save(f"keyframes/keyframe_{keyframe_index:03d}.jpg")
                print(f"Saved keyframe {keyframe_index}")
                keyframe_index += 1

elif args.type == "delta":
    # pict_type 1 => I/intra
    # pict_type 2 => P/predicted
    # pict_type 3 => B/bi-directional predicted
    for i, packet in enumerate(container.demux(video_stream)):
        for frame in packet.decode():
            print(f"Frame {frame.pts}: keyframe={frame.key_frame}, pict_type={frame.pict_type}")
        if i == 20:
            break

elif args.type == "kf_split":
    keyframe_pts = []
    for packet in container.demux(video_stream):
        if packet.is_keyframe:
            keyframe_pts.append(float(packet.pts * packet.time_base))

    for i, kf in enumerate(keyframe_pts):
        print(f"Keyframe {i+1} timestamps (seconds): {kf}")
