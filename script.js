// Background music: start the <audio id="song"> at START_AT seconds, as soon as the
// browser allows. Browsers block sound until the visitor interacts with the page, so if
// autoplay is refused, start on the first click or key press anywhere (including the book button).
// When the track ends it goes back to START_AT and plays again.
const START_AT = 9; // seconds
const song = document.getElementById('song');

function rewind() {
  song.currentTime = START_AT;
}

if (song.readyState >= 1) rewind();
else song.addEventListener('loadedmetadata', rewind, { once: true });

song.addEventListener('ended', () => {
  rewind();
  song.play();
});

song.play().catch(() => {
  const start = () => {
    song.play().catch(() => {});
    document.removeEventListener('pointerdown', start);
    document.removeEventListener('keydown', start);
  };
  document.addEventListener('pointerdown', start);
  document.addEventListener('keydown', start);
});
