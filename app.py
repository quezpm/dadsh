from http.server import BaseHTTPRequestHandler, HTTPServer


PAGE = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f8e8ed">
  <title>Happy Birthday, Justin!</title>
  <style>
    :root {
      color-scheme: light;
      --rose: #b94e70;
      --deep-rose: #793a52;
      --pink: #f8e8ed;
      --paper: #fffaf8;
      --ink: #503c42;
    }

    * { box-sizing: border-box; }

    body {
      min-height: 100vh;
      margin: 0;
      padding: 48px 20px 72px;
      color: var(--ink);
      background:
        radial-graadient(ellipse at 12% 18%, #fff8f8 0, transparent 30%),
        radial-gradient(ellipse at 88% 78%, #f2d3de 0, transparent 34%),
        var(--pink);
      font-family: Georgia, "Times New Roman", serif;
    }

    button, input { font: inherit; }

    .page {
      width: min(100%, 760px);
      margin: 0 auto;
      text-align: center;
    }

    .eyebrow {
      margin: 0 0 12px;
      color: var(--rose);
      font: 700 0.76rem/1.4 Arial, sans-serif;
      letter-spacing: 0.2em;
      text-transform: uppercase;
    }

    h1 {
      margin: 0;
      color: var(--deep-rose);
      font-size: clamp(2.2rem, 8vw, 4.2rem);
      font-weight: 500;
      letter-spacing: -0.045em;
    }

    .intro {
      margin: 14px auto 34px;
      color: #80646d;
      font-size: 1.05rem;
    }

    .envelope-wrap {
      width: min(100%, 430px);
      margin: 0 auto;
      perspective: 1000px;
    }

    .envelope {
      position: relative;
      display: grid;
      width: 100%;
      min-height: 255px;
      place-items: center;
      overflow: hidden;
      border: 1px solid #e8c1ce;
      border-radius: 12px;
      background: linear-gradient(145deg, #f8cbd7, #eaaabd);
      box-shadow: 0 22px 50px #92516a29, 0 3px 8px #92516a15;
      transition: opacity 500ms ease, transform 700ms ease, min-height 500ms ease;
    }

    .envelope::before,
    .envelope::after {
      position: absolute;
      inset: 0;
      content: "";
      pointer-events: none;
    }

    .envelope::before {
      background: linear-gradient(35deg, transparent 49.7%, #d992a8 50%, transparent 50.5%),
                  linear-gradient(-35deg, transparent 49.7%, #d992a8 50%, transparent 50.5%);
    }

    .envelope::after {
      top: 0;
      right: 0;
      bottom: auto;
      left: 0;
      height: 55%;
      background: linear-gradient(155deg, #f3bacb, #e9a4b9);
      clip-path: polygon(0 0, 100% 0, 50% 100%);
      transform-origin: top;
      transition: transform 650ms ease;
    }

    .seal {
      position: absolute;
      z-index: 1;
      top: 52%;
      left: 50%;
      display: grid;
      width: 54px;
      height: 54px;
      place-items: center;
      border: 1px solid #fff9;
      border-radius: 50%;
      color: white;
      background: var(--rose);
      box-shadow: 0 4px 10px #793a5233;
      font-size: 1.5rem;
      transform: translate(-50%, -50%);
      transition: opacity 250ms ease;
    }

    .open-button {
      position: absolute;
      z-index: 2;
      right: 0;
      bottom: 23px;
      left: 0;
      width: fit-content;
      margin: auto;
      padding: 11px 20px;
      border: 0;
      border-radius: 999px;
      color: white;
      background: var(--deep-rose);
      box-shadow: 0 4px 12px #793a5230;
      cursor: pointer;
      font: 700 0.9rem Arial, sans-serif;
      transition: background 180ms ease, transform 180ms ease;
    }

    .open-button:hover { background: #613044; transform: translateY(-2px); }
    .open-button:focus-visible, .photo-button:focus-visible {
      outline: 3px solid #793a52;
      outline-offset: 4px;
    }

    .card-scene.is-open .envelope {
      min-height: 0;
      opacity: 0;
      transform: rotateX(18deg) translateY(-26px) scale(0.94);
      pointer-events: none;
    }

    .card-scene.is-open .envelope::after { transform: rotateX(180deg); }
    .card-scene.is-open .seal { opacity: 0; }

    .letter {
      margin-top: 26px;
      padding: clamp(22px, 5vw, 48px);
      border: 1px solid #f0d9de;
      border-radius: 18px;
      background: var(--paper);
      box-shadow: 0 22px 55px #92516a20;
      text-align: left;
      animation: reveal 700ms cubic-bezier(.2, .75, .25, 1) both;
    }

    .letter[hidden] { display: none; }

    @keyframes reveal {
      from { opacity: 0; transform: translateY(18px) scale(.98); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }

    .photo-frame {
      position: relative;
      display: grid;
      min-height: 230px;
      margin-bottom: 30px;
      overflow: hidden;
      place-items: center;
      border: 1px solid #efd6dd;
      border-radius: 12px;
      background:
        radial-gradient(circle at 20% 20%, #fff8f9 0 9%, transparent 10%),
        linear-gradient(135deg, #f8e4e9, #f2d1da);
      text-align: center;
    }

    .photo-frame img {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }

    .photo-placeholder {
      max-width: 290px;
      padding: 30px 20px;
      color: #946c78;
      font: 0.95rem/1.6 Arial, sans-serif;
    }

    .photo-placeholder span {
      display: block;
      margin-bottom: 8px;
      font-size: 2.2rem;
    }

    .photo-button {
      position: absolute;
      right: 12px;
      bottom: 12px;
      z-index: 1;
      padding: 10px 14px;
      border: 1px solid #fff;
      border-radius: 999px;
      color: var(--deep-rose);
      background: #fffaf8ed;
      box-shadow: 0 2px 8px #503c4220;
      cursor: pointer;
      font: 700 0.8rem Arial, sans-serif;
    }

    .photo-button:hover { background: white; }
    #photoInput { display: none; }

    .letter h2 {
      margin: 0 0 24px;
      color: var(--deep-rose);
      font-size: clamp(1.7rem, 5vw, 2.35rem);
      font-weight: 500;
      line-height: 1.25;
      text-align: center;
    }

    .letter p {
      margin: 0 0 18px;
      font-size: 1.04rem;
      line-height: 1.85;
    }

    .signature {
      margin: 27px 0 0;
      color: var(--rose);
      font-size: 1.2rem;
      text-align: center;
    }

    .footer {
      margin: 28px 0 0;
      color: #9c7782;
      font-size: 0.9rem;
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
      }
    }
  </style>
</head>
<body>
  <main class="page">
    <p class="eyebrow">A little something for your birthday</p>
    <h1>For Justin, with love 💗</h1>
    <p class="intro">There’s a birthday wish waiting just for you.</p>

    <div class="card-scene" id="cardScene">
      <div class="envelope-wrap">
        <div class="envelope">
          <span class="seal" aria-hidden="true">♥</span>
          <button class="open-button" id="openCard" type="button" aria-expanded="false">
            Open your card
          </button>
        </div>
      </div>

      <article class="letter" id="letter" aria-label="Birthday message" hidden>
        <div class="photo-frame">
          <div class="photo-placeholder" id="photoPlaceholder">
            <span aria-hidden="true">🌷</span>
            Add your favorite photo of Justin to make this card extra special.
          </div>
          <img id="photo" alt="Your birthday photo" hidden>
          <input id="photoInput" type="file" accept="image/*">
          <button class="photo-button" id="choosePhoto" type="button">Add a photo</button>
        </div>

        <h2>Happy Birthday, Justin Brix Pasco! 🥳💗</h2>
        <p>Who would've thought that we'd meet unexpectedly and eventually get to know each other? It's funny how we discovered that we have something in common, especially when it comes to love life. It turns out that we're both a little bobo when it comes to love HAHAHA! But anyway, I hope that someday, the right timing and the right person will finally find their way into our lives. Someone who will make us realize why things didn't work out with the wrong people before.</p>
        <p>I also want to take this opportunity to thank you for all the little things you've done for me. Thank you for making my morning extra special with your greetings and flowers. Thank you rin sa mga pagkaon nga genuinely nimo gihatag sa ako, and especially for buying me medicine when I was sick. I may not always express it, but I genuinely appreciate your thoughtfulness and the way you show your care through simple actions. Those little gestures might seem ordinary to you, but they mean a lot to me. I'm grateful that I got to meet someone as thoughtful as you unexpectedly.</p>
        <p>As you celebrate another year of your life, I hope you'll always be blessed with good health, genuine happiness, and countless opportunities. Always take care of yourself and never forget to enjoy life despite all the challenges that come your way.</p>
        <p>And of course, padayon lang sa imong engineering journey! I know nga lisod jud kaayo ang journey mahimong engineer, with all the sleepless nights, exhausting examinations, and countless academic challenges. But I hope you never lose the courage to keep going. Laban lang always, because all your sacrifices will eventually be worth it. One day, you'll proudly look back and realize how far you've come.</p>
        <p>I wish you nothing but the best in life. May you achieve all your dreams, find the happiness you deserve, and meet the person who will love you at the right time. I hope life becomes kinder to you, and may you never run out of reasons to smile.</p>
        <p>Happy birthday once again, Dadsh! Stay healthy, stay humble, and keep fighting. God bless you always! 💗</p>
        <p class="signature">With love, today and always 💕</p>
      </article>
    </div>
    <p class="footer">Made with lots of love, just for you.</p>
  </main>

  <script>
    const cardScene = document.getElementById("cardScene");
    const openCard = document.getElementById("openCard");
    const letter = document.getElementById("letter");
    const photoInput = document.getElementById("photoInput");
    const photo = document.getElementById("photo");
    const photoPlaceholder = document.getElementById("photoPlaceholder");
    const choosePhoto = document.getElementById("choosePhoto");
    let photoUrl;

    openCard.addEventListener("click", () => {
      cardScene.classList.add("is-open");
      openCard.setAttribute("aria-expanded", "true");
      letter.hidden = false;
      window.setTimeout(() => letter.scrollIntoView({ behavior: "smooth", block: "start" }), 160);
    });

    choosePhoto.addEventListener("click", () => photoInput.click());
    photoInput.addEventListener("change", () => {
      const file = photoInput.files && photoInput.files[0];
      if (!file) return;
      if (!file.type.startsWith("image/")) {
        window.alert("Please choose an image file.");
        photoInput.value = "";
        return;
      }
      if (photoUrl) URL.revokeObjectURL(photoUrl);
      photoUrl = URL.createObjectURL(file);
      photo.src = photoUrl;
      photo.hidden = false;
      photoPlaceholder.hidden = true;
    });
  </script>
</body>
</html>
"""


class BirthdayCardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return

        content = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        print(f"{self.address_string()} - {format % args}")


if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    print(f"Birthday card is ready at http://{address[0]}:{address[1]}")
    HTTPServer(address, BirthdayCardHandler).serve_forever()