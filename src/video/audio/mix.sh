# Duck music under the voice (sidechain), then loudness-normalize.
ffmpeg -y -i music.wav -i voice.wav -filter_complex "[1]aformat=channel_layouts=stereo,asplit=2[v1][v2];[0]volume=0.55[m];[m][v1]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=350[d];[d][v2]amix=inputs=2:weights='1 1.5':normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9" -ar 48000 -c:a pcm_s16le mix.wav
