# 🎵 YouTube Downloader

A unified YouTube downloader with dual modes: **MP3 Audio** (fast) and **MP4 Video** (robust). Features an intuitive GUI, parallel downloads, and advanced error handling.

## ✨ Features

### 🎵 MP3 Mode (Audio Only)
- **Fast Downloads**: Optimized for speed with parallel processing
- **Quality**: 128kbps MP3 format
- **Concurrent Downloads**: Up to 3 simultaneous downloads
- **Smart Extraction**: Direct audio extraction from best available source

### 🎬 MP4 Mode (Video + Audio)
- **Robust Downloads**: Advanced retry strategies and error recovery
- **Quality Options**: Best, 1080p, 720p, 480p, 360p
- **Configurable Retries**: 3-10 retry attempts per video
- **Smart Fallback**: Automatically downgrades quality on failure
- **Anti-Detection**: Rotating user agents to prevent blocking
- **Progressive Strategy**: Multiple download strategies on failure

### 🛠️ Common Features
- **Clean Interface**: Modern, intuitive GUI
- **Batch Downloads**: Multiple URLs at once (one per line or space-separated)
- **Real-time Logs**: Detailed progress and error messages
- **Default Folders**: Auto-creates organized download directories
- **Cross-platform**: Works on Windows, macOS, and Linux

## 📦 Installation

### Requirements
```bash
pip install yt-dlp
```

**Optional (for MP3 conversion):**
- FFmpeg must be installed and in PATH

### Quick Install
```bash
# Install yt-dlp
pip install yt-dlp

# Run the application
python YoutubeDownloader.py
```

## 🚀 Usage

### Launch Application
```bash
python YoutubeDownloader.py
```
Or open YoutubeDownloader.exe file

### Step-by-Step
1. **Select Mode**: Choose MP3 (audio) or MP4 (video)
2. **Choose Folder**: Select download destination (or use default)
3. **Paste URLs**: Add YouTube links (one per line or space-separated)
4. **Configure** (MP4 only): Select quality and retry count
5. **Download**: Click the download button
6. **Wait**: Monitor progress in real-time log

### Keyboard Shortcuts
- `Ctrl + Enter` in URL field: Start download

## 📁 Download Locations

**Default folders** (auto-created):
- MP3: `~/Downloads/YouTube_MP3/`
- MP4: `~/Downloads/YouTube_MP4/`

## ⚙️ MP4 Configuration Options

### Quality Settings
- **best**: Highest available quality
- **1080p**: Full HD (if available)
- **720p**: HD (recommended for balance)
- **480p**: Standard definition
- **360p**: Low quality, small files

### Retry Strategies
Downloads attempt up to 4 different strategies:
1. **Attempt 1**: Requested quality format
2. **Attempt 2**: Lower quality MP4
3. **Attempt 3**: Any available format
4. **Attempt 4**: Universal MP4 360p format

## 🎯 URL Input Formats

All formats supported:
```
# One per line
https://youtube.com/watch?v=VIDEO_ID1
https://youtube.com/watch?v=VIDEO_ID2

# Space-separated
https://youtube.com/watch?v=VIDEO_ID1 https://youtube.com/watch?v=VIDEO_ID2

# Comma-separated
https://youtube.com/watch?v=VIDEO_ID1, https://youtube.com/watch?v=VIDEO_ID2

# Mixed
https://youtube.com/watch?v=VIDEO_ID1 https://youtube.com/watch?v=VIDEO_ID2
https://youtube.com/watch?v=VIDEO_ID3, https://youtube.com/watch?v=VIDEO_ID4
```

## 🔧 Technical Details

### MP3 Downloader
- **Engine**: yt-dlp
- **Format**: Best audio → MP3 128kbps
- **Workers**: 3 parallel downloads
- **Post-processing**: FFmpeg audio extraction
- **Fragments**: 4 concurrent fragment downloads

### MP4 Downloader
- **Engine**: yt-dlp with advanced options
- **Format**: MP4 video+audio merge
- **Retry Logic**: 4-tier progressive strategy
- **Rate Limiting**: 0.5-3s delays between requests
- **User Agents**: 5 rotating agents
- **Downloads**: Sequential to avoid blocking

### Project Structure
```
youtube_downloader.py
├── DownloadModeSelector    # Initial mode selection window
├── YouTubeMP3Downloader    # Fast MP3 audio downloader
└── YouTubeMP4Downloader    # Robust MP4 video downloader
```

## 📊 Performance

### MP3 Mode
- **Single Video**: ~10-30 seconds
- **3 Videos**: ~15-45 seconds (parallel)
- **10 Videos**: ~1-2 minutes (parallel batches)

### MP4 Mode
- **Single Video**: ~30 seconds - 5 minutes (depends on quality/size)
- **Multiple Videos**: Sequential with 1-3s delays between
- **Retry Overhead**: +2-6 seconds per retry attempt

## ❌ Common Errors & Solutions

### "yt-dlp is not installed"
```bash
pip install yt-dlp
```

### "FFmpeg not found" (MP3 mode)
**Windows:**
1. Download FFmpeg from https://ffmpeg.org/download.html
2. Add to PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg  # Debian/Ubuntu
sudo yum install ffmpeg  # CentOS/RHEL
```

### "Access forbidden" / "403 Error"
- Video may be region-restricted
- Try different quality setting
- Wait a few minutes and retry
- Check if video is private/deleted

### "Age restriction" / "Sign in required"
- Video has age restrictions
- Cannot bypass without authentication
- Try downloading a different video

### Downloads are slow
- Check internet connection
- Lower quality setting (MP4)
- Reduce concurrent downloads
- Some videos are naturally slower due to server limits

## 🔒 Limitations

- **Playlists**: Not supported (use individual video URLs)
- **Private Videos**: Cannot download
- **Age-Restricted**: May fail without authentication
- **Live Streams**: May not work reliably
- **Geographic Restrictions**: Cannot bypass region locks
- **Copyright**: Respect content creators' rights

## 🆘 Troubleshooting

### Application won't start
```bash
# Update yt-dlp
pip install --upgrade yt-dlp

# Check Python version (requires 3.7+)
python --version
```

### Downloads fail immediately
- Verify URL is correct and video exists
- Check internet connection
- Try updating yt-dlp: `pip install --upgrade yt-dlp`

### GUI appears but buttons don't work
- Check console for error messages
- Ensure download folder is writable
- Try running as administrator (Windows)

### No audio in MP4
- Video may not have audio track
- Try different quality setting
- Re-download with MP3 mode if only audio needed

## ⚖️ Legal Disclaimer

This tool is for personal use only. Users are responsible for complying with YouTube's Terms of Service and copyright laws. Downloading copyrighted content without permission may be illegal in your jurisdiction.

## 📄 License

Free to use and modify for personal use.

---

**Version**: 2.0  
**Python**: 3.7+  
**Dependencies**: yt-dlp, tkinter (included in Python)  
**Optional**: FFmpeg (for MP3 conversion)  
**Last Updated**: 2024
**Made by**: Loïs Beeckmans & IA