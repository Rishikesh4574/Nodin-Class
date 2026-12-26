from resemblyzer import VoiceEncoder, preprocess_wav
import numpy as np
import io
import librosa
import streamlit as st
import torch


@st.cache_resource
def load_voice_encoder():
    # PyTorch 2.6+ defaults torch.load(..., weights_only=True), which fails
    # on resemblyzer's legacy checkpoint format.
    original_torch_load = torch.load

    def _torch_load_legacy(*args, **kwargs):
        kwargs.setdefault("weights_only", False)
        return original_torch_load(*args, **kwargs)

    torch.load = _torch_load_legacy
    try:
        return VoiceEncoder()
    finally:
        torch.load = original_torch_load


def get_voice_embedding(audio_bytes):
    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        wav = preprocess_wav(audio)
        embeddings = encoder.embed_utterance(wav)

        return embeddings.tolist()

    except Exception as e:
        st.error(f"Voice recog error: {e}")
        return None

def identify_speaker(new_embeddings, candidate_dict, threshold=0.65):
    if new_embeddings is None or not candidate_dict:
        return None, 0.0

    best_sid = None
    best_score = -1.0   

    new_vec = np.array(new_embeddings, dtype=float)
    for sid, stored_embedding in candidate_dict.items():
        if stored_embedding:
            similarity = float(np.dot(new_vec, np.array(stored_embedding, dtype=float)))
            if similarity > best_score:
                best_score = similarity
                best_sid = sid


    if best_score >= threshold:
        return best_sid, best_score

    else:
        return None, best_score
    


def process_bulk_audio(audio_bytes, candidate_dict, threshold = 0.65):
    try:
        encoder = load_voice_encoder()

        audio, sr = librosa.load(io.BytesIO(audio_bytes), sr=16000)
        segments = librosa.effects.split(audio, top_db=30)

        identified_results = {}

        for start, end in segments:
            if (end-start) < sr * 0.5:
                continue
            else:
                segment_audio = audio[start : end]
                wav = preprocess_wav(segment_audio)

                embedding = encoder.embed_utterance(wav)

                sid, score = identify_speaker(embedding, candidate_dict, threshold)

                if sid:
                    if sid not in identified_results or score > identified_results[sid]:
                        identified_results[sid] = score

        return identified_results

    except Exception as e:
        st.error(f"Bulk process error: {e}")
        return {}