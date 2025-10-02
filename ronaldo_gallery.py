# ronaldo_gallery.py
# Cristiano Ronaldo Gallery with slideshow, modal viewer, rainbow background & background music

from flask import Flask, render_template_string

app = Flask(__name__)

# --- Cristiano Ronaldo images with metadata ---
IMAGES = [
    {"url": "/static/ronaldo1.jpg", "title": "Cristiano Ronaldo Portrait", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo2.jpg", "title": "Ronaldo Training Session", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo3.jpg", "title": "Ronaldo Celebrating Goal", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo4.jpg", "title": "Ronaldo at Juventus", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo5.jpg", "title": "Ronaldo at Real Madrid", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo6.jpg", "title": "Ronaldo in Portugal National Team", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo7.jpg", "title": "Ronaldo Free Kick", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo8.jpg", "title": "Ronaldo with Ball", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo9.jpg", "title": "Ronaldo Smiling", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo10.jpg", "title": "Ronaldo in Action", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo11.jpg", "title": "Ronaldo with Fans", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo12.jpg", "title": "Ronaldo Training Drill", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo13.jpg", "title": "Ronaldo Celebrating", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo14.jpg", "title": "Ronaldo in Match", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo15.jpg", "title": "Ronaldo with Trophy", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo16.jpg", "title": "Ronaldo Running", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo17.jpg", "title": "Ronaldo on Field", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo18.jpg", "title": "Ronaldo with Ball Control", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo19.jpg", "title": "Ronaldo Celebrating Victory", "credit": "My Gallery", "license": "Personal Use", "page": "#"},
    {"url": "/static/ronaldo20.jpg", "title": "Ronaldo in Action Shot", "credit": "My Gallery", "license": "Personal Use", "page": "#"}
]

# --- HTML Template ---
HTML = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<title>Cristiano Ronaldo Gallery</title>
<style>
  html,body{margin:0;font-family:Arial, sans-serif;color:#fff}
  body{
    background: linear-gradient(135deg, red, orange, yellow, green, blue, indigo, violet, black, white, skyblue, pink);
    background-size:400% 400%;
    animation: rainbow 18s ease infinite;
    display:flex;align-items:center;justify-content:center;padding:28px;
  }
  @keyframes rainbow {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
  .container{width:100%;max-width:1100px;background:rgba(6,10,16,0.85);border-radius:14px;padding:20px}
  h1{text-align:center;margin:0 0 20px 0}
  .controls{text-align:center;margin-bottom:16px}
  .btn{background:linear-gradient(90deg,#7be7a2,#46c2ff);border:none;padding:10px 16px;margin:6px;border-radius:8px;color:#000;font-weight:bold;cursor:pointer}
  .gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px}
  .card{background:rgba(255,255,255,0.08);border-radius:10px;padding:8px;text-align:center;cursor:pointer;transition:transform 0.2s}
  .card:hover{transform:scale(1.05)}
  .card img{width: 100%;border-radius: 20px;object-fit: contain;height: auto;max-height: 350px;background: #000;}
  .meta{font-size:12px;color:#ddd;margin-top:6px}
  a{color:#7be7a2;text-decoration:none}
  /* Modal */
  .modal{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.85);align-items:center;justify-content:center;z-index:100}
  .modal-content{max-width:90%;max-height:90%;background:#111;padding:20px;border-radius:12px;text-align:center}
  .modal-content img{max-width:100%;max-height:80vh;object-fit:contain;border-radius:8px;background: #000}
  .close{position:absolute;top:20px;right:30px;font-size:28px;cursor:pointer;color:white}
  .nav-btn{margin:10px;padding:8px 12px;border:none;border-radius:6px;background:#7be7a2;color:#000;font-weight:bold;cursor:pointer}
  audio{display:none}
</style>
</head>
<body>
  <audio id="bg-music" loop>
    <source src="https://upload.wikimedia.org/wikipedia/commons/5/57/Soccer_Crowd_Sound.ogg" type="audio/ogg">
  </audio>

  <div class="container">
    <h1>⚽ Cristiano Ronaldo Gallery ⚽</h1>
    <div class="controls">
      <button class="btn" onclick="startSlideshow()">Start Slideshow 🎞️</button>
      <button class="btn" onclick="stopSlideshow()">Stop Slideshow ⏹️</button>
      <button class="btn" onclick="toggleMusic()">🎶 Toggle Music</button>
      <button class="btn" onclick="location.reload()">Play Again 🔁</button>
    </div>
    <div class="gallery">
      {% for img in images %}
      <div class="card" onclick="openModal({{ loop.index0 }})">
        <img src="{{ img.url }}" alt="{{ img.title }}">
        <div class="meta"><strong>{{ img.title }}</strong></div>
        <div class="meta">Credit: {{ img.credit }}</div>
        <div class="meta"><a href="{{ img.page }}" target="_blank">{{ img.license }}</a></div>
      </div>
      {% endfor %}
    </div>
  </div>

  <!-- Modal -->
  <div id="modal" class="modal">
    <span class="close" onclick="closeModal()">&times;</span>
    <div class="modal-content">
      <img id="modal-img" src="">
      <div id="modal-title" style="margin:8px 0;color:#fff"></div>
      <div>
        <button class="nav-btn" onclick="prevImg()">⏮ Prev</button>
        <button class="nav-btn" onclick="nextImg()">Next ⏭</button>
      </div>
    </div>
  </div>

<script>
  const images = {{ images|tojson }};
  let currentIndex = 0;
  let slideshowInterval = null;
  const music = document.getElementById("bg-music");

  function openModal(index){
    currentIndex = index;
    document.getElementById("modal").style.display = "flex";
    showImage();
  }
  function closeModal(){
    document.getElementById("modal").style.display = "none";
    stopSlideshow();
  }
  function showImage(){
    const img = images[currentIndex];
    document.getElementById("modal-img").src = img.url;
    document.getElementById("modal-title").innerHTML = "<strong>" + img.title + "</strong><br/>Credit: " + img.credit;
  }
  function nextImg(){
    currentIndex = (currentIndex + 1) % images.length;
    showImage();
  }
  function prevImg(){
    currentIndex = (currentIndex - 1 + images.length) % images.length;
    showImage();
  }
  function startSlideshow(){
    stopSlideshow();
    slideshowInterval = setInterval(nextImg, 3000);
    if(document.getElementById("modal").style.display !== "flex"){
      openModal(0);
    }
    if(music.paused){ music.play(); }
  }
  function stopSlideshow(){
    if(slideshowInterval){ clearInterval(slideshowInterval); slideshowInterval = null; }
  }
  function toggleMusic(){
    if(music.paused){ music.play(); }
    else{ music.pause(); }
  }
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML, images=IMAGES)

if __name__ == "__main__":
    print("✅ Open http://127.0.0.1:5000 to see Ronaldo's gallery")
    app.run(debug=True)