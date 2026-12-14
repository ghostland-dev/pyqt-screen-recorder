from moviepy.editor import VideoFileClip, AudioFileClip, CompositeVideoClip, TextClip
from moviepy.video.fx.all import resize, crop, rotate
import os

class VideoEditor:
    def __init__(self):
        self.video_clip = None
        self.audio_clip = None
        self.effects = []
        
    def load_video(self, video_path):
        self.video_clip = VideoFileClip(video_path)
        
    def load_audio(self, audio_path):
        self.audio_clip = AudioFileClip(audio_path)
        
    def add_text(self, text, position='center', fontsize=24, color='white'):
        text_clip = TextClip(
            text,
            fontsize=fontsize,
            color=color,
            bg_color='transparent'
        ).set_position(position)
        self.effects.append(text_clip)
        
    def add_effect(self, effect_type, **kwargs):
        if effect_type == 'resize':
            self.video_clip = self.video_clip.fx(resize, **kwargs)
        elif effect_type == 'crop':
            self.video_clip = self.video_clip.fx(crop, **kwargs)
        elif effect_type == 'rotate':
            self.video_clip = self.video_clip.fx(rotate, **kwargs)
            
    def export(self, output_path, codec='libx264', audio_codec='aac'):
        # Création du clip final avec les effets
        final_clip = self.video_clip
        if self.effects:
            final_clip = CompositeVideoClip([final_clip] + self.effects)
            
        # Ajout de l'audio si disponible
        if self.audio_clip:
            final_clip = final_clip.set_audio(self.audio_clip)
            
        # Exportation
        final_clip.write_videofile(
            output_path,
            codec=codec,
            audio_codec=audio_codec,
            threads=4,
            fps=30
        )
        
    def get_video_info(self):
        if self.video_clip:
            return {
                'duration': self.video_clip.duration,
                'size': self.video_clip.size,
                'fps': self.video_clip.fps
            }
        return None
        
    def close(self):
        if self.video_clip:
            self.video_clip.close()
        if self.audio_clip:
            self.audio_clip.close()
        self.effects = [] 