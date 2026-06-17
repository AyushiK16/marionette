import spotipy
from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv

load_dotenv()

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id= os.getenv('SPOTIPY_CLIENT_ID'),
    client_secret= os.getenv('SPOTIPY_CLIENT_SECRET'),
    redirect_uri= os.getenv('SPOTIPY_REDIRECT_URI'),
    scope="user-modify-playback-state user-read-playback-state user-library-read"
))

def play_pause():
    playback = sp.current_playback()
    if playback and playback['is_playing']:
        sp.pause_playback()
    else:
        sp.start_playback()

def next_track():
    sp.next_track()

def previous_track():
    sp.previous_track() 

def volume_up():
    playback = sp.current_playback()
    if playback:
        current_volume = playback['device']['volume_percent']
        new_volume = min(100, current_volume + 10)
        sp.volume(new_volume)

def volume_down():
    playback = sp.current_playback()
    if playback:
        current_volume = playback['device']['volume_percent']
        new_volume = max(0, current_volume - 10)
        sp.volume(new_volume)
