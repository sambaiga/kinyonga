// Turns the slides of a .kn-carousel into a carousel with arrows, dots, swipe and keys.
// Without this script the slides stay in a stack, so the page still works.
(() => {
  const root = document.querySelector(".kn-carousel");
  if (!root) return;
  const track = root.querySelector(".kn-track");
  const slides = [...root.querySelectorAll(".kn-slide")];
  if (slides.length < 2) return;
  const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let current = 0;
  let timer = null;
  let playing = !still;
  let startX = 0;

  root.classList.add("is-ready");
  const control = (cls, label, icon) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = cls;
    button.setAttribute("aria-label", label);
    button.innerHTML = `<i class="bi bi-${icon}" aria-hidden="true"></i>`;
    return button;
  };
  const previous = control("kn-nav kn-prev", "Previous slide", "chevron-left");
  const next = control("kn-nav kn-next", "Next slide", "chevron-right");
  const toggle = control("kn-play", "Pause the slides", "pause-fill");
  const dots = document.createElement("div");
  dots.className = "kn-dots";
  const buttons = slides.map((_, index) => {
    const dot = document.createElement("button");
    dot.type = "button";
    dot.setAttribute("aria-label", `Show slide ${index + 1}`);
    dot.addEventListener("click", () => show(index));
    dots.append(dot);
    return dot;
  });
  root.append(previous, next, toggle, dots);

  function show(index) {
    current = (index + slides.length) % slides.length;
    track.style.transform = `translateX(-${current * 100}%)`;
    slides.forEach((slide, i) => {
      slide.inert = i !== current;
      slide.setAttribute("aria-hidden", i !== current);
    });
    buttons.forEach((dot, i) => {
      dot.classList.toggle("active", i === current);
      dot.setAttribute("aria-current", i === current);
    });
  }
  function start() {
    stop();
    if (playing) timer = setInterval(() => show(current + 1), 6000);
  }
  function stop() {
    clearInterval(timer);
    timer = null;
  }

  previous.addEventListener("click", () => show(current - 1));
  next.addEventListener("click", () => show(current + 1));
  toggle.addEventListener("click", () => {
    playing = !playing;
    toggle.setAttribute("aria-label", playing ? "Pause the slides" : "Play the slides");
    toggle.innerHTML = `<i class="bi bi-${playing ? "pause" : "play"}-fill" aria-hidden="true"></i>`;
    start();
  });
  root.addEventListener("mouseenter", stop);
  root.addEventListener("mouseleave", start);
  root.addEventListener("focusin", stop);
  root.addEventListener("focusout", start);
  root.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") show(current - 1);
    if (event.key === "ArrowRight") show(current + 1);
  });
  root.addEventListener("touchstart", (event) => { startX = event.touches[0].clientX; }, { passive: true });
  root.addEventListener("touchend", (event) => {
    const distance = startX - event.changedTouches[0].clientX;
    if (Math.abs(distance) > 50) show(current + (distance > 0 ? 1 : -1));
  }, { passive: true });
  show(0);
  start();
})();
