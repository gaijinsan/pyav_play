import av
import wave
import numpy as np

container = av.open("example.mp4")
for stream in container.streams:
    print(stream.type, stream.codec_context.name)

audio_stream = container.streams.audio[0]

with wave.open("output.wav", "wb") as f:
    f.setnchannels(audio_stream.codec_context.channels)
    f.setsampwidth(2)
    f.setframerate(audio_stream.codec_context.rate)

    # Decode and resample if needed
    resampler = av.audio.resampler.AudioResampler(
        format="s16",
        layout="stereo",
        rate=audio_stream.codec_context.rate,
    )

    for packet in container.demux(audio_stream):
        for frame in packet.decode():
            # Resample may return one or more frames
            new_frames = resampler.resample(frame)
            if not isinstance(new_frames, list):
                new_frames = [new_frames]
            for new_frame in new_frames:
                arr = new_frame.to_ndarray()
                interleaved = arr.T.flatten().astype(np.int16)
                f.writeframes(interleaved.tobytes())

    # Flush the resampler
    for new_frame in resampler.resample(None) or []:
        arr = new_frame.to_ndarray()
        interleaved = arr.T.flatten().astype(np.int16)
        f.writeframes(interleaved.tobytes())
