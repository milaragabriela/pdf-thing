const song = document.getElementById('song');
const toggle = document.getElementById('sound-toggle');

function render() {
  const playing = !song.paused;
  toggle.textContent = playing ? '♪ Pause music' : '♪ Play music';
  toggle.setAttribute('aria-label', playing ? 'Pause music' : 'Play music');
}

song.addEventListener('play', render);
song.addEventListener('pause', render);

toggle.addEventListener('click', () => (song.paused ? song.play() : song.pause()));

// Browsers usually block autoplay with sound until the visitor interacts with the page.
// Try right away; if blocked, start on the first click or key press anywhere
// (including the "Open the PDF" button).
song.play().catch(() => {
  const start = (event) => {
    if (event.target !== toggle) song.play().catch(() => {});
  };
  document.addEventListener('pointerdown', start, { once: true });
  document.addEventListener('keydown', start, { once: true });
});
